const { kv } = require('@vercel/kv');

const clientId = process.env.GOOGLE_CLIENT_ID;
const clientSecret = process.env.GOOGLE_CLIENT_SECRET;
const callback = process.env.OAUTH_CALLBACK_URL;
const scope = 'https://www.googleapis.com/auth/drive.readonly https://www.googleapis.com/auth/drive.file';

module.exports = async (req, res) => {
  const url = new URL(req.url, `https://${req.headers.host}`);
  const action = url.searchParams.get('action') || 'start';
  const state = url.searchParams.get('state');
  if (action === 'start') {
    if (!state) return res.status(400).send('Missing state');
    const auth = new URL('https://accounts.google.com/o/oauth2/v2/auth');
    auth.search = new URLSearchParams({client_id: clientId, redirect_uri: callback, response_type: 'code', scope, access_type: 'offline', prompt: 'consent', state});
    return res.redirect(auth.toString());
  }
  if (action === 'link') {
    if (!state) return res.status(400).json({error:'missing_state'});
    const auth = new URL('https://accounts.google.com/o/oauth2/v2/auth');
    auth.search = new URLSearchParams({client_id: clientId, redirect_uri: callback, response_type: 'code', scope, access_type: 'offline', prompt: 'consent', state});
    const shortened = await (await fetch('https://zip1.io/api/create', {method:'POST', headers:{'content-type':'application/json'}, body:JSON.stringify({url:auth.toString()})})).json();
    return res.status(200).json({url: shortened.short_url || auth.toString()});
  }
  if (action === 'poll') {
    if (!state) return res.status(400).json({error:'missing_state'});
    const value = await kv.get(`oauth:${state}`);
    if (!value) return res.status(202).json({pending:true});
    await kv.del(`oauth:${state}`);
    return res.status(200).json(value);
  }
  if (action === 'callback') {
    if (!state || !url.searchParams.get('code')) return res.status(400).send('OAuth failed');
    const body = new URLSearchParams({client_id: clientId, client_secret: clientSecret, code: url.searchParams.get('code'), redirect_uri: callback, grant_type:'authorization_code'});
    const token = await (await fetch('https://oauth2.googleapis.com/token',{method:'POST',headers:{'content-type':'application/x-www-form-urlencoded'},body})).json();
    if (token.error) return res.status(400).send(token.error_description || token.error);
    await kv.set(`oauth:${state}`, token, {ex:600});
    return res.send('Google Drive is gekoppeld. Je kunt dit venster sluiten.');
  }
  return res.status(404).send('Not found');
};
