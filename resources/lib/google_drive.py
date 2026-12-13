import os, json, time, urllib.parse, requests, uuid
import xbmc, xbmcgui, xbmcaddon, xbmcvfs

AUTH_URL = 'https://libreelec-backupper-oauth.vercel.app/api?action=link&state='
API = 'https://www.googleapis.com/drive/v3'
SCOPE = 'https://www.googleapis.com/auth/drive.readonly https://www.googleapis.com/auth/drive.file'

class GoogleDrive:
    def __init__(self, addon=None):
        self.addon = addon or xbmcaddon.Addon()
        self.profile = xbmcvfs.translatePath(self.addon.getAddonInfo('profile'))
        if not os.path.isdir(self.profile): os.makedirs(self.profile)
        self.token_file = os.path.join(self.profile, 'google_drive_token.json')
        self.token = self._load()

    def _load(self):
        try:
            with open(self.token_file, 'r') as f: return json.load(f)
        except Exception: return None

    def _save(self):
        with open(self.token_file, 'w') as f: json.dump(self.token, f)

    def token_status(self):
        """Return a human-readable access-token status for the account menu."""
        if not self.token or not self.token.get('access_token'):
            return False, 'Google Drive is not connected.'
        obtained = float(self.token.get('obtained_at', 0) or 0)
        if not obtained:
            try:
                obtained = os.path.getmtime(self.token_file)
            except OSError:
                obtained = time.time()
        expires = int(self.token.get('expires_in', 0) or 0)
        if not expires:
            expires = 3600
        remaining = int(obtained + expires - time.time())
        if remaining <= 0:
            return False, 'Google Drive access token has expired. Reconnect Google Drive.'
        hours, seconds = divmod(remaining, 3600)
        minutes = seconds // 60
        refresh_expires = int(self.token.get('refresh_token_expires_in', 7 * 86400) or 7 * 86400)
        refresh_remaining = int(obtained + refresh_expires - time.time())
        refresh_days = max(0, refresh_remaining // 86400)
        return True, 'Google Drive connected. Reauthorization needed in about %d days. Access token refreshes automatically.' % refresh_days

    def notify_token_status(self):
        if not self.token:
            return
        connected, status = self.token_status()
        obtained = float(self.token.get('obtained_at', 0) or 0)
        if not obtained:
            try: obtained = os.path.getmtime(self.token_file)
            except OSError: obtained = time.time()
        refresh_expires = int(self.token.get('refresh_token_expires_in', 7 * 86400) or 7 * 86400)
        refresh_remaining = int(obtained + refresh_expires - time.time())
        if connected and refresh_remaining > 86400:
            # Still show one concise status notification on each Kodi boot.
            pass
        marker = os.path.join(self.profile, '.google_drive_token_boot')
        try:
            boot_id = open('/proc/sys/kernel/random/boot_id').read().strip()
        except IOError:
            boot_id = time.strftime('%Y-%m-%d')
        try:
            if open(marker).read().strip() == boot_id:
                return
        except IOError:
            pass
        try:
            with open(marker, 'w') as stream:
                stream.write(boot_id)
            xbmcgui.Dialog().notification('Google Drive', status, xbmcgui.NOTIFICATION_WARNING, 8000)
        except Exception:
            pass

    def reload_token(self):
        """Reload a token written by the authorization dialog in this process."""
        if not self.token:
            self.token = self._load()
        return self.token

    def disconnect(self):
        self.token = None
        try:
            os.remove(self.token_file)
        except OSError:
            pass
        return True

    def authorize(self):
        # Google OAuth is currently restricted to authorised test users. Show
        # this before opening the browser so users know exactly what to do.
        contact_email = 'thedjskywalker' + '@' + 'gmail' + '.' + 'com'
        xbmcgui.Dialog().ok(
            self.addon.getLocalizedString(32180),
            self.addon.getLocalizedString(32181) % contact_email
        )
        state = uuid.uuid4().hex
        link_response = requests.get(AUTH_URL + urllib.parse.quote(state), timeout=30)
        url = link_response.json().get('url') if link_response.ok else None
        if not url:
            xbmcgui.Dialog().ok('Google Drive', 'Kan geen korte loginlink maken.'); return False
        xbmcgui.Dialog().ok('Google Drive - inloggen', 'Open deze link op elk apparaat met internet:\n\n%s' % url)
        poll_url = 'https://libreelec-backupper-oauth.vercel.app/api?action=poll&state=' + state
        deadline = time.time() + 600; token = {}
        while time.time() < deadline:
            time.sleep(3)
            response = requests.get(poll_url, timeout=30)
            if response.status_code == 200:
                token = response.json(); break
        if 'access_token' not in token:
            xbmcgui.Dialog().ok('Google Drive', 'Token ophalen mislukt:\n\n%s' % token.get('error_description', token.get('error', 'onbekende fout'))); return False
        token['obtained_at'] = time.time()
        self.token = token; self._save(); xbmcgui.Dialog().ok('Google Drive', 'Koppelen gelukt.'); return True

    def _request(self, method, url, **kwargs):
        # Authorization is intentionally explicit: opening the addon must not
        # unexpectedly launch the Google device-login dialog.
        if not self.reload_token(): raise RuntimeError('Google Drive is not gekoppeld')
        headers = kwargs.pop('headers', {}); headers['Authorization'] = 'Bearer ' + self.token['access_token']
        r = requests.request(method, url, headers=headers, **kwargs)
        if r.status_code == 401 and self.token.get('refresh_token'):
            raise RuntimeError('Google Drive-sessie verlopen; koppel Google Drive opnieuw')
        r.raise_for_status(); return r

    def list_files(self, folder='root'):
        q = "'%s' in parents and trashed=false" % folder
        return self._request('GET', API + '/files', params={'q': q, 'fields': 'files(id,name,size,modifiedTime,mimeType)', 'pageSize': 1000}).json().get('files', [])

    def find_or_create_folder(self, name):
        for f in self.list_files():
            if f['name'] == name and f.get('mimeType') == 'application/vnd.google-apps.folder': return f['id']
        return self._request('POST', API + '/files', json={'name': name, 'mimeType': 'application/vnd.google-apps.folder'}).json()['id']

    def folder_id(self, path):
        current = 'root'
        for name in [p for p in (path or '').split(':', 1)[-1].split('/') if p]:
            found = [f for f in self.list_files(current) if f.get('name') == name and f.get('mimeType') == 'application/vnd.google-apps.folder']
            current = found[0]['id'] if found else self.find_or_create_folder(name)
        return current

    def files_in(self, path):
        return self.list_files(self.folder_id(path))

    def folders_in(self, folder_id='root'):
        return [f for f in self.list_files(folder_id) if f.get('mimeType') == 'application/vnd.google-apps.folder']

    def upload(self, local_path, path, name, progress=None, limiter=None):
        parent = self.folder_id(path)
        metadata = {'name': name, 'parents': [parent]}
        size = os.path.getsize(local_path)
        r = self._request('POST', 'https://www.googleapis.com/upload/drive/v3/files', params={'uploadType': 'resumable'}, json=metadata, headers={'X-Upload-Content-Type': 'application/zip', 'X-Upload-Content-Length': str(size)})
        upload_url = r.headers.get('Location')
        if not upload_url: raise RuntimeError('Google Drive gaf geen resumable upload-URL terug')
        sent = 0; chunk_size = 8 * 1024 * 1024
        with open(local_path, 'rb') as stream:
            while sent < size:
                chunk = stream.read(chunk_size)
                end = sent + len(chunk) - 1
                response = requests.put(upload_url, headers={'Content-Length': str(len(chunk)), 'Content-Range': 'bytes %d-%d/%d' % (sent, end, size), 'Content-Type': 'application/zip'}, data=chunk, timeout=300)
                if response.status_code not in (200, 201, 308): response.raise_for_status()
                sent += len(chunk)
                if limiter: limiter.wait(len(chunk))
                if progress: progress(sent, size)
        return True

    def download(self, path, name, local_path):
        files = [f for f in self.files_in(path) if f.get('name') == name]
        if not files: return False
        r = self._request('GET', API + '/files/' + files[0]['id'], params={'alt': 'media'}, stream=True)
        with open(local_path, 'wb') as out:
            for chunk in r.iter_content(1024 * 1024): out.write(chunk)
        return True

    def delete(self, path, name):
        files = [f for f in self.files_in(path) if f.get('name') == name]
        if not files: return False
        self._request('DELETE', API + '/files/' + files[0]['id'])
        return True
