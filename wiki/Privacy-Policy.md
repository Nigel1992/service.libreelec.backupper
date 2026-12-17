# Privacy Policy - LibreELEC Backupper

## Introduction
LibreELEC Backupper is an open-source Kodi addon that allows users to create backups of their LibreELEC/Kodi system configuration and restore them later. This privacy policy explains how we handle user data.

## Data We Collect

### Google Drive Authentication
When users connect their Google Drive account through the addon, the following data is handled:
- **OAuth 2.0 tokens**: Access tokens and refresh tokens are stored locally on the user's device
- **Google Drive file metadata**: File names, sizes, and modification times are cached when browsing/backing up to Google Drive
- **No personal Google data**: We do not access or store emails, passwords, or other Google account personal information

### Local Storage
- Backup archive files are stored locally on the user's LibreELEC/Kodi device
- No data is sent to external servers except through user-initiated Google Drive operations

### Addon Usage Statistics (Optional)
The addon may collect anonymous usage statistics to help improve the addon. This is opt-out enabled via settings.

## Data We Do NOT Collect
- We do not collect your Google email address or password
- We do not track your browsing activity
- We do not store your personal files beyond what you explicitly backup
- We do not share data with third parties

## How We Use Your Data
- Google Drive backups: To store and retrieve your Kodi/LibreELEC system backups
- Token refresh: To automatically renew OAuth tokens when they expire
- Error reporting: To improve addon stability (anonymized)

## External Services
- **Google Drive**: Used for remote backup storage. Subject to Google's [Privacy Policy](https://policies.google.com/privacy)
- **Vercel**: Hosts the OAuth callback endpoint. Subject to Vercel's [Privacy Policy](https://vercel.com/privacy)

## Children's Privacy
We do not knowingly collect personal data from children under 13. This addon is intended for general audiences.

## Changes to This Privacy Policy
We may update our privacy policy from time to time. We will notify users of any changes by updating this page.

## Contact
If you have questions about this privacy policy, you can contact us via:
- GitHub Issues: https://github.com/Nigel1992/service.libreelec.backupper/issues
- Forum: https://forum.libreelec.tv/thread/29619-addon-libreelec-backup-automated-system-backup-solution/

## Acceptance
By using LibreELEC Backupper, you accept the terms of this privacy policy.