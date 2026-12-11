# Installation Guide

This guide will help you install LibreELEC Backupper on your system.

## Recommended: install from the Nigel1992 Kodi repository

Installing through the repository is recommended because Kodi can install updates automatically.

1. Download the latest repository ZIP from the [Nigel1992 Kodi Repository](https://github.com/Nigel1992/kodi-repository/releases/latest).
2. In Kodi, open **Add-ons** → **Add-on browser** → **Install from zip file**.
3. Select the downloaded `repository.nigel1992-*.zip` file.
4. Open **Install from repository** → **Nigel1992 Repository** → **Program add-ons**.
5. Select **LibreELEC Backupper** and choose **Install**.

## Direct ZIP installation

Use this method if you are testing a development version or the repository is temporarily unavailable.

1. Visit the [LibreELEC Backupper Releases page](https://github.com/Nigel1992/service.libreelec.backupper/releases/latest).
2. Download `service.libreelec.backupper-1.5.8.zip` or the newest release ZIP.
3. In Kodi, open **Add-ons** → **Add-on browser** → **Install from zip file**.
4. Select the downloaded addon ZIP and wait for the installation confirmation.

## Installation Steps

1. Open Kodi on your LibreELEC system
2. Go to Add-ons
3. Select "Install from zip file"
4. Navigate to where you downloaded the zip file
5. Select `service.libreelec.backupper-1.2.0.zip`
6. Wait for the installation confirmation

## Initial Setup

After installation:

1. Configure Backup Location
   - Choose Local or Remote storage
   - Select SMB, NFS, FTP, SFTP, WebDAV, or Google Drive when using remote storage
   - For Google Drive, choose **Manage Google Drive account** and complete browser login

2. Configure Scheduling (New!)
   - Enable/disable automated backups
   - Choose backup frequency (Daily/Weekly/Monthly)
   - Set preferred backup time
   - Configure retention settings

3. Choose Backup Items
   - Select which items to include
   - Configure compression settings
   - Set notification preferences

4. Test Configuration
   - Run a test backup
   - Verify backup location access
   - Check notifications

### Google Drive setup

> **Important: Google Drive is currently in OAuth testing mode.** Send the
> Google account email address that you will use for login to
> **thedjskywalker [at] gmail [dot] com** before connecting. The account must be added as
> an authorised test user. Send only the email address—never send your Google
> password, client secret, or verification code.

1. Open addon settings and set **Storage Type** to **Google Drive**.
2. Select **Manage Google Drive account** → **Connect Google Drive**.
3. Open the displayed short login link in any browser and approve access.
4. Return to Kodi and wait for the connected confirmation.
5. Use **Select remote folder** to browse Drive and choose a backup folder.

No rclone installation, Google password, or manual client secret is needed.

## Next Steps

- Read the [Configuration Guide](Configuration) for detailed settings
- Set up your [Backup Strategy](Backup)
- Learn about [Restore Options](Restore)

## Troubleshooting

If you encounter any issues during installation:
- Check the [Troubleshooting Guide](Troubleshooting)
- Visit our [FAQ](FAQ)
- Report issues on [GitHub](https://github.com/Nigel1992/service.libreelec.backupper/issues)
