# LibreELEC Backupper 1.5.9

Released 2026-12-13.

## Remote connections

- Fixed SMB connection-state restoration, anonymous SMB URLs, and escaping of special characters in credentials.
- Restored NFS mount setup and improved FTP passive-mode compatibility.
- Added percentage-based upload bandwidth limiting to Google Drive, SMB, NFS, FTP, SFTP, and WebDAV uploads.
- Added a visible multi-sample upload-speed test and clearer network settings.

## Google Drive

- Reloads the saved token immediately after OAuth so the first backup does not require a Kodi restart.
- Added reconnect/disconnect controls under Manage Google Drive account.
- Added access-token status, automatic refresh handling, and reauthorization tracking for older test-mode token files.
- Shows one reauthorization status notification per Kodi boot and warns when less than 24 hours remain.

## Kodi and deployment

- Removed the duplicate successful-connection popup.
- Added colour-coded main-menu actions.
- Fixed Kodi add-on checker validation issues in metadata length and icon dimensions.
- Restricted Vercel OAuth deployments to relevant Google OAuth changes committed to `main`.
