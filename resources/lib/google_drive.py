import os, json, time, urllib.parse, requests, uuid
import xbmc, xbmcgui, xbmcaddon, xbmcvfs

AUTH_URL = 'https://libreelec-backupper-oauth.vercel.app/api?action=link&state='
REFRESH_URL = 'https://libreelec-backupper-oauth.vercel.app/api?action=refresh'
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

    def _token_obtained_at(self):
        """Timestamp when the current access token was issued."""
        obtained = float(self.token.get('obtained_at', 0) or 0)
        if not obtained:
            try:
                obtained = os.path.getmtime(self.token_file)
            except OSError:
                obtained = time.time()
        return obtained

    def _refresh_obtained_at(self):
        """Timestamp when the current refresh token was issued."""
        obtained = float(self.token.get('refresh_obtained_at', 0) or 0)
        if obtained:
            return obtained
        return self._token_obtained_at()

    def _access_remaining(self):
        expires = int(self.token.get('expires_in', 0) or 0)
        if not expires:
            expires = 3600
        return int(self._token_obtained_at() + expires - time.time())

    def _refresh_expires_at(self):
        """Absolute timestamp when the refresh token expires, or 0 if unknown."""
        expires_at = float(self.token.get('refresh_expires_at', 0) or 0)
        if expires_at:
            return expires_at
        refresh_expires = int(self.token.get('refresh_token_expires_in', 0) or 0)
        if refresh_expires:
            return self._refresh_obtained_at() + refresh_expires
        return 0

    def token_status(self):
        """Return a human-readable status for the connected Google account."""
        if not self.token:
            return False, 'Google Drive is not connected.'

        if self.token.get('refresh_token'):
            # Access tokens are short-lived and renewed automatically. Only the
            # refresh token expiry matters for the user-facing status.
            refresh_expires_at = self._refresh_expires_at()
            if refresh_expires_at:
                refresh_remaining = int(refresh_expires_at - time.time())
                if refresh_remaining <= 0:
                    return False, 'Google Drive authorization has expired. Reconnect Google Drive.'
                expiry_date = time.strftime('%d %b %Y', time.localtime(refresh_expires_at))
                days = max(0, refresh_remaining // 86400)
                hours = max(0, refresh_remaining // 3600)
                if days >= 1:
                    return True, 'Google Drive connected. Reauthorization needed by %s (about %d day%s).' % (expiry_date, days, '' if days == 1 else 's')
                return True, 'Google Drive connected. Reauthorization needed by %s (about %d hour%s).' % (expiry_date, hours, '' if hours == 1 else 's')
            return True, 'Google Drive connected.'

        if not self.token.get('access_token'):
            return False, 'Google Drive is not connected.'
        remaining = self._access_remaining()
        if remaining <= 0:
            return False, 'Google Drive access token has expired. Reconnect Google Drive.'
        hours, seconds = divmod(remaining, 3600)
        minutes = seconds // 60
        return True, 'Google Drive connected. Access token expires in %dh %02dm.' % (hours, minutes)

    def refresh_access_token(self):
        """Exchange the stored refresh token for a new access token."""
        refresh_token = (self.token or {}).get('refresh_token')
        if not refresh_token:
            return False
        # Preserve the original refresh-token issue time before obtained_at is
        # updated for the new access token.
        if 'refresh_obtained_at' not in self.token:
            self.token['refresh_obtained_at'] = self._refresh_obtained_at()
        try:
            response = requests.post(REFRESH_URL, json={'refresh_token': refresh_token}, timeout=30)
            if not response.ok:
                xbmc.log('GoogleDrive: token refresh failed (%s)' % response.status_code, xbmc.LOGWARNING)
                return False
            data = response.json()
            if not data.get('access_token'):
                xbmc.log('GoogleDrive: token refresh returned no access token', xbmc.LOGWARNING)
                return False
            self.token['access_token'] = data['access_token']
            self.token['expires_in'] = int(data.get('expires_in', 3600) or 3600)
            self.token['obtained_at'] = time.time()
            if data.get('scope'):
                self.token['scope'] = data['scope']
            if data.get('refresh_token'):
                self.token['refresh_token'] = data['refresh_token']
                self.token['refresh_obtained_at'] = self.token['obtained_at']
            if data.get('refresh_token_expires_in'):
                # Google reports the remaining refresh-token lifetime in
                # seconds from now, so store an absolute expiry instead.
                self.token['refresh_expires_at'] = time.time() + int(data['refresh_token_expires_in'])
                self.token.pop('refresh_token_expires_in', None)
            self._save()
            xbmc.log('GoogleDrive: access token refreshed', xbmc.LOGINFO)
            return True
        except Exception as exc:
            xbmc.log('GoogleDrive: token refresh error: %s' % exc, xbmc.LOGWARNING)
            return False

    def notify_token_status(self):
        if not self.token:
            return
        _connected, status = self.token_status()
        marker = os.path.join(self.profile, '.google_drive_token_boot_v2')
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
            xbmc.log('GoogleDrive: boot notification: %s' % status, xbmc.LOGINFO)
            try:
                icon = self.addon.getAddonInfo('icon')
            except Exception:
                icon = ''
            if not icon:
                icon = os.path.join(self.addon.getAddonInfo('path'), 'icon.png')
            icon = xbmcvfs.translatePath(icon)
            xbmc.log('GoogleDrive: boot notification icon: %s' % icon, xbmc.LOGINFO)
            xbmcgui.Dialog().notification('Google Drive', status, icon, 10000)
            with open(marker, 'w') as stream:
                stream.write(boot_id)
        except Exception as exc:
            xbmc.log('GoogleDrive: boot notification failed: %s' % exc, xbmc.LOGWARNING)

    def reload_token(self):
        """Reload the token so other processes see refreshed credentials."""
        token = self._load()
        if token:
            self.token = token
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
        if token.get('refresh_token'):
            token['refresh_obtained_at'] = token['obtained_at']
        if token.get('refresh_token_expires_in'):
            # Store the refresh-token expiry as an absolute timestamp so it
            # stays correct after later access-token refreshes.
            token['refresh_expires_at'] = token['obtained_at'] + int(token['refresh_token_expires_in'])
            token.pop('refresh_token_expires_in', None)
        self.token = token; self._save(); xbmcgui.Dialog().ok('Google Drive', 'Koppelen gelukt.'); return True

    def _request(self, method, url, **kwargs):
        # Authorization is intentionally explicit: opening the addon must not
        # unexpectedly launch the Google device-login dialog.
        if not self.reload_token(): raise RuntimeError('Google Drive is not connected')
        if self._access_remaining() <= 60:
            self.refresh_access_token()
        headers = kwargs.pop('headers', {}); headers['Authorization'] = 'Bearer ' + self.token['access_token']
        r = requests.request(method, url, headers=headers, **kwargs)
        if r.status_code == 401 and self.token.get('refresh_token'):
            if self.refresh_access_token():
                headers['Authorization'] = 'Bearer ' + self.token['access_token']
                r = requests.request(method, url, headers=headers, **kwargs)
        if r.status_code == 401:
            raise RuntimeError('Google Drive authorization expired. Reconnect Google Drive.')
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

    def upload(self, local_path, path, name, progress=None, limiter=None, return_metadata=False):
        parent = self.folder_id(path)
        metadata = {'name': name, 'parents': [parent]}
        size = os.path.getsize(local_path)
        r = self._request(
            'POST',
            'https://www.googleapis.com/upload/drive/v3/files',
            params={'uploadType': 'resumable', 'fields': 'id,size'},
            json=metadata,
            headers={
                'X-Upload-Content-Type': 'application/zip',
                'X-Upload-Content-Length': str(size),
            }
        )
        upload_url = r.headers.get('Location')
        if not upload_url: raise RuntimeError('Google Drive gaf geen resumable upload-URL terug')
        sent = 0
        chunk_size = 8 * 1024 * 1024
        no_progress_responses = 0
        with open(local_path, 'rb') as stream:
            while sent < size:
                stream.seek(sent)
                chunk = stream.read(chunk_size)
                end = sent + len(chunk) - 1
                response = requests.put(
                    upload_url,
                    headers={
                        'Content-Length': str(len(chunk)),
                        'Content-Range': 'bytes %d-%d/%d' % (sent, end, size),
                        'Content-Type': 'application/zip',
                    },
                    data=chunk,
                    timeout=300
                )
                if response.status_code in (200, 201):
                    if sent + len(chunk) != size:
                        raise RuntimeError('Google Drive completed the upload before all bytes were sent')
                    uploaded_file = response.json()
                    if not isinstance(uploaded_file, dict) or not uploaded_file.get('id'):
                        raise RuntimeError('Google Drive did not confirm the uploaded file exists')
                    if return_metadata:
                        return uploaded_file
                    if int(uploaded_file.get('size', -1)) != size:
                        raise RuntimeError('Google Drive did not confirm the complete uploaded file size')
                    return True
                if response.status_code != 308:
                    response.raise_for_status()

                range_header = response.headers.get('Range', '')
                try:
                    acknowledged = int(range_header.rsplit('-', 1)[1]) + 1
                except (IndexError, ValueError):
                    acknowledged = 0
                if acknowledged <= sent:
                    no_progress_responses += 1
                    if no_progress_responses >= 3:
                        raise RuntimeError('Google Drive upload made no progress after repeated resume responses')
                else:
                    no_progress_responses = 0
                if acknowledged >= size:
                    raise RuntimeError('Google Drive reported an incomplete upload after receiving all bytes')
                sent = acknowledged
                if limiter: limiter.wait(len(chunk))
                if progress: progress(sent, size)
        raise RuntimeError('Google Drive upload ended without a completion response')

    def download(self, path, name, local_path):
        files = [f for f in self.files_in(path) if f.get('name') == name]
        if not files: return False
        r = self._request('GET', API + '/files/' + files[0]['id'], params={'alt': 'media'}, stream=True)
        with open(local_path, 'wb') as out:
            for chunk in r.iter_content(1024 * 1024): out.write(chunk)
        return True

    def delete_by_id(self, file_id):
        """Delete a Drive file by ID, avoiding ambiguous duplicate names."""
        if not file_id:
            return False
        self._request('DELETE', API + '/files/' + urllib.parse.quote(str(file_id), safe=''))
        return True

    def delete(self, path, name):
        files = [f for f in self.files_in(path) if f.get('name') == name]
        if not files: return False
        return self.delete_by_id(files[0]['id'])
