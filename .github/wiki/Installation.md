# Installation Guide

This guide will help you install LibreELEC Backupper on your system.

## Download

1. Visit the [Releases Page](https://github.com/Nigel1992/service.libreelec.backupper/releases/latest)
2. Download `service.libreelec.backupper-1.5.8.zip` or the newest release ZIP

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
