const { kv } = require('@vercel/kv');

const clientId = process.env.GOOGLE_CLIENT_ID;
const clientSecret = process.env.GOOGLE_CLIENT_SECRET;
const callback = process.env.OAUTH_CALLBACK_URL;
const scope = 'https://www.googleapis.com/auth/drive.readonly https://www.googleapis.com/auth/drive.file';

const SITE = {
  title: 'LibreELEC Backupper',
  github: 'https://github.com/Nigel1992/service.libreelec.backupper',
  forum: 'https://forum.libreelec.tv/thread/29619-addon-libreelec-backup-automated-system-backup-solution/',
};

function page(title, body) {
  return `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${title}</title>
<style>body{font-family:system-ui,-apple-system,Segoe UI,Roboto,Ubuntu,sans-serif;max-width:860px;margin:40px auto;padding:0 16px;line-height:1.6;color:#1f2937}a{color:#0b63c9}h1,h2{line-height:1.25}code{background:#f3f4f6;padding:2px 4px;border-radius:4px}</style></head><body>${body}</body></html>`;
}
function homePage() {
  return page(SITE.title, `
<h1>${SITE.title}</h1>
<p>LibreELEC Backupper is an open-source Kodi add-on for backing up and restoring LibreELEC/Kodi system settings and configurations. It supports local and remote storage, including Google Drive.</p>
<ul>
  <li><a href="${SITE.github}">Project home (GitHub)</a></li>
  <li><a href="${SITE.github}/releases">Releases</a></li>
  <li><a href="${SITE.forum}">Support forum</a></li>
  <li><a href="/privacy">Privacy Policy</a></li>
  <li><a href="/terms">Terms of Service</a></li>
</ul>
<p>Contact: <a href="${SITE.github}/issues">GitHub Issues</a></p>`);
}
function privacyPage() {
  return page('Privacy Policy - ' + SITE.title, `
<h1>Privacy Policy - ${SITE.title}</h1>
<p><strong>Last updated:</strong> 2026-12-18</p>
<h2>Introduction</h2>
<p>LibreELEC Backupper is an open-source Kodi add-on that creates backups of LibreELEC/Kodi system configuration and restores them. This policy explains what data is handled when you use the add-on and its optional Google Drive connection.</p>
<h2>Data the add-on handles</h2>
<h3>Google Drive authentication (optional)</h3>
<ul>
  <li><strong>OAuth 2.0 tokens</strong> (access token and refresh token) are stored locally on your own device inside the add-on profile. They are used only to access your Google Drive on your behalf.</li>
  <li><strong>Google Drive file metadata</strong> (file names, sizes, modification times, folder IDs) is read to list, upload, download, and delete backup files you select or create.</li>
  <li><strong>No Google password</strong> is collected by the add-on. Sign-in happens on Google’s consent screen.</li>
</ul>
<h3>Local backup data</h3>
<ul>
  <li>Backup archives are created and stored on your device and/or on storage locations you configure (local, SMB/NFS/FTP/SFTP/WebDAV, or your Google Drive).</li>
</ul>
<h2>Data we do not collect</h2>
<ul>
  <li>We do not collect or store your Google account password.</li>
  <li>We do not sell or share your personal data with third parties.</li>
  <li>We do not track your browsing activity.</li>
  <li>The add-on does not upload your backups to the developer; backups go only to destinations you configure.</li>
</ul>
<h2>How data is used</h2>
<ul>
  <li>To authenticate with Google Drive and keep the connection working (token refresh).</li>
  <li>To list, upload, download, and manage backup files in the Google Drive folder you choose.</li>
  <li>To create and restore backups on your device.</li>
</ul>
<h2>Third-party services</h2>
<ul>
  <li><strong>Google Drive / Google OAuth</strong> — used only when you connect Google Drive. Governed by <a href="https://policies.google.com/privacy">Google’s Privacy Policy</a> and <a href="https://policies.google.com/terms">Terms</a>.</li>
  <li><strong>Vercel</strong> — hosts the small OAuth callback/relay used during Google Drive sign-in. It temporarily holds an OAuth state/token handoff for the sign-in flow; it does not store your backup files. Governed by <a href="https://vercel.com/legal/privacy-policy">Vercel’s Privacy Policy</a>.</li>
</ul>
<h2>Data storage and security</h2>
<p>OAuth tokens and backups remain under your control on your device and your chosen storage. You can disconnect Google Drive in the add-on settings, which removes the stored token from your device.</p>
<h2>Children’s privacy</h2>
<p>This add-on is not directed to children under 13 and does not knowingly collect personal information from children.</p>
<h2>Changes</h2>
<p>We may update this policy and will post the updated version on this page with a new date.</p>
<h2>Contact</h2>
<p>For questions, open an issue at <a href="${SITE.github}/issues">${SITE.github}/issues</a> or visit the <a href="${SITE.forum}">LibreELEC forum thread</a>.</p>`);
}
function termsPage() {
  return page('Terms of Service - ' + SITE.title, `
<h1>Terms of Service - ${SITE.title}</h1>
<p><strong>Last updated:</strong> 2026-12-18</p>
<h2>About</h2>
<p>LibreELEC Backupper is an open-source Kodi add-on for backing up and restoring LibreELEC/Kodi configuration. By using it, you agree to these terms.</p>
<h2>License</h2>
<p>The add-on is provided under the <a href="${SITE.github}/blob/main/LICENSE">GPL-2.0-or-later</a> license.</p>
<h2>Your responsibility</h2>
<ul>
  <li>You are responsible for the backups you create and where you store them.</li>
  <li>Verify backups and test restores; no backup tool can guarantee recovery in every situation.</li>
  <li>Keep your Google account and storage credentials secure.</li>
</ul>
<h2>Google Drive</h2>
<p>If you connect Google Drive, you also agree to Google’s terms and policies. The add-on accesses only the Drive data needed for the backup features you use.</p>
<h2>Disclaimer</h2>
<p>The add-on is provided “as is”, without warranties of any kind. To the maximum extent permitted by law, the authors are not liable for data loss, downtime, or other damages arising from use of the add-on.</p>
<h2>Contact</h2>
<p><a href="${SITE.github}/issues">${SITE.github}/issues</a></p>`);
}

async function readBody(req) {
  if (req.body && typeof req.body === 'object') return req.body;
  if (typeof req.body === 'string') {
    try { return JSON.parse(req.body); } catch (e) { return Object.fromEntries(new URLSearchParams(req.body)); }
  }
  return await new Promise((resolve) => {
    let data = '';
    req.on('data', (chunk) => { data += chunk; });
    req.on('end', () => {
      try { resolve(JSON.parse(data)); } catch (e) { resolve(Object.fromEntries(new URLSearchParams(data))); }
    });
  });
}

module.exports = async (req, res) => {
  const url = new URL(req.url, `https://${req.headers.host}`);
  const pathname = url.pathname.replace(/\/+$/, '') || '/';
  const action = url.searchParams.get('action');

  // Public pages for Google OAuth branding / verification.
  if (req.method === 'GET' && (pathname === '/' || pathname === '/index.html' || (action === 'page' && url.searchParams.get('name') === 'home'))) {
    res.setHeader('content-type', 'text/html; charset=utf-8');
    return res.status(200).send(homePage());
  }
  if (req.method === 'GET' && (pathname === '/privacy' || pathname === '/privacy-policy' || (action === 'page' && url.searchParams.get('name') === 'privacy'))) {
    res.setHeader('content-type', 'text/html; charset=utf-8');
    return res.status(200).send(privacyPage());
  }
  if (req.method === 'GET' && (pathname === '/terms' || pathname === '/terms-of-service' || (action === 'page' && url.searchParams.get('name') === 'terms'))) {
    res.setHeader('content-type', 'text/html; charset=utf-8');
    return res.status(200).send(termsPage());
  }
  // Serve Google Search Console HTML verification file if present (e.g. /googleXXXX.html).
  if (req.method === 'GET' && /^\/google[a-z0-9]+\.html$/i.test(pathname)) {
    const name = pathname.split('/').pop();
    res.setHeader('content-type', 'text/plain; charset=utf-8');
    return res.status(200).send(`google-site-verification: ${name}`);
  }

  const state = url.searchParams.get('state');
  const oauthAction = action || 'start';
  if (oauthAction === 'start') {
    if (!state) return res.status(400).send('Missing state');
    const auth = new URL('https://accounts.google.com/o/oauth2/v2/auth');
    auth.search = new URLSearchParams({client_id: clientId, redirect_uri: callback, response_type: 'code', scope, access_type: 'offline', prompt: 'consent', state});
    return res.redirect(auth.toString());
  }
  if (oauthAction === 'link') {
    if (!state) return res.status(400).json({error:'missing_state'});
    const auth = new URL('https://accounts.google.com/o/oauth2/v2/auth');
    auth.search = new URLSearchParams({client_id: clientId, redirect_uri: callback, response_type: 'code', scope, access_type: 'offline', prompt: 'consent', state});
    const shortened = await (await fetch('https://zip1.io/api/create', {method:'POST', headers:{'content-type':'application/json'}, body:JSON.stringify({url:auth.toString()})})).json();
    return res.status(200).json({url: shortened.short_url || auth.toString()});
  }
  if (oauthAction === 'poll') {
    if (!state) return res.status(400).json({error:'missing_state'});
    const value = await kv.get(`oauth:${state}`);
    if (!value) return res.status(202).json({pending:true});
    await kv.del(`oauth:${state}`);
    return res.status(200).json(value);
  }
  if (oauthAction === 'refresh') {
    if (req.method !== 'POST') return res.status(405).json({error:'method_not_allowed'});
    const body = await readBody(req);
    if (!body.refresh_token) return res.status(400).json({error:'missing_refresh_token'});
    const params = new URLSearchParams({client_id: clientId, client_secret: clientSecret, refresh_token: body.refresh_token, grant_type: 'refresh_token'});
    const token = await (await fetch('https://oauth2.googleapis.com/token', {method:'POST', headers:{'content-type':'application/x-www-form-urlencoded'}, body:params})).json();
    if (token.error) return res.status(400).json(token);
    return res.status(200).json(token);
  }
  if (oauthAction === 'callback') {
    if (!state || !url.searchParams.get('code')) return res.status(400).send('OAuth failed');
    const body = new URLSearchParams({client_id: clientId, client_secret: clientSecret, code: url.searchParams.get('code'), redirect_uri: callback, grant_type:'authorization_code'});
    const token = await (await fetch('https://oauth2.googleapis.com/token',{method:'POST',headers:{'content-type':'application/x-www-form-urlencoded'},body})).json();
    if (token.error) return res.status(400).send(token.error_description || token.error);
    await kv.set(`oauth:${state}`, token, {ex:600});
    return res.send('Google Drive is connected. You can close this window.');
  }
  return res.status(404).send('Not found');
};
