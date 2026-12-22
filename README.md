<meta name="google-site-verification" content="LoyYGkVMdaTsbqfT73voEkJYd77UesedTnxGDmZfNAs" />

<div align="center">

[![Discord](https://img.shields.io/discord/1468295714961494029?color=7289da&label=Join%20Our%20Discord&logo=discord&logoColor=white&style=for-the-badge)](https://discord.gg/9F2NZuydXT)
[![Vibe Coded](https://img.shields.io/badge/Vibe_Coded-✨-8A2BE2?style=for-the-badge)](https://github.com)

</div>

<div align="center">

<img src="resources/icon.png" alt="LibreELEC Backupper" width="192" height="192">

</div>

# LibreELEC Backupper

Reliable, user-friendly backups for LibreELEC and Kodi.

![Version](https://img.shields.io/badge/version-1.5.11-1597D4.svg)
![License](https://img.shields.io/badge/license-GPL--2.0-2E7D32.svg)
![Kodi](https://img.shields.io/badge/Kodi-20%2B-11B5E4.svg)
![LibreELEC](https://img.shields.io/badge/LibreELEC-10%2B-0A84FF.svg)

[Download the latest release](https://github.com/Nigel1992/service.libreelec.backupper/releases) ·
[Report an issue](https://github.com/Nigel1992/service.libreelec.backupper/issues) ·
[Kodi forum](https://forum.libreelec.tv/thread/29619-addon-libreelec-backup-automated-system-backup-solution/) ·
[Discord community](https://discord.gg/9F2NZuydXT)

LibreELEC Backupper creates compressed, restorable backup archives of your
Kodi and LibreELEC setup. It supports local storage and remote destinations,
including direct Google Drive integration—without rclone.

This Kodi backup addon is designed for LibreELEC users who want reliable,
automated system backups and easy restores. Use it for Kodi configuration,
add-on data, media databases, repositories, network settings, and other
LibreELEC system files.

**Keywords:** LibreELEC backup, Kodi backup addon, Kodi restore, Google Drive
backup, NAS backup, SMB backup, SFTP backup, scheduled system backup, and
remote backup for LibreELEC.


## 🌟 Features

### Core Features
- **Smart Backup Rotation** - Intelligent management of backup files with configurable retention policies
- **Multiple Storage Options** - Local, SMB, NFS, FTP, SFTP, WebDAV, and Google Drive
- **Automated Scheduling** - Set up daily, weekly, or monthly backups
- **Email Notifications** - Get detailed backup status notifications
- **Flexible Configuration** - Choose exactly what to backup
- **Beautiful UI** - Modern and intuitive interface
- **Real-time Progress** - Live tracking of backup operations
- **Secure Storage** - Support for encrypted remote connections

### Remote storage

| Destination | Highlights |
| --- | --- |
| Local | Store backups on the LibreELEC device |
| SMB / NFS | Use a NAS or network share |
| FTP / SFTP / WebDAV | Connect to compatible remote servers |
| Google Drive | Browser login, visual folder selection, chunked uploads, and restore support |

### What Can Be Backed Up
- 📁 System Configuration Files
- 🔌 Installed Add-ons
- 🎮 Add-on User Data and Settings
- ▶️ Kodi Video Database (watch status and resume positions)
- 📦 Repositories
- 🔗 Media Sources

## 📦 Latest Updates

### Version 1.5.11 (December 22, 2026) — HOTFIX: Scheduler, remote validation, and duplicate-run fixes
- Fixed recurring scheduled backups and catch-up for the latest missed occurrence
- Made reminders follow the configured schedule and include the missed occurrence date
- Checks remote destinations can upload and remove a temporary file before building a backup
- Verifies remote uploads against the exact completed file size and retries incomplete transfers up to three times
- Rejects incomplete Google Drive resumable uploads instead of accepting a final HTTP 308 response
- Reports actionable scheduled failure reasons, including expired Google Drive authorization
- Prevents manual and scheduled backups from running concurrently and records manual backup state
- Retries failed scheduled backups after 15 minutes; each retry builds a fresh backup and restarts the upload
- Manual failures retry only when a scheduled backup is due; scheduled retries rebuild the backup after the 15-minute cooldown
- Fixed the Test Connection result dialog appearing behind the add-on main menu
- Fixed backup rotation not recognizing Google Drive backups; it now lists Drive files, orders them by `modifiedTime`, and deletes by file ID
- Corrected SMB/NFS rotation to inspect the actual remote location instead of the local staging folder
- Made rotation consistent across local, SMB, NFS, FTP, SFTP, WebDAV, and Google Drive, and protected the newly created backup
- Fixed Keep Both Ends rotation with odd limits, including a limit of one

### Version 1.5.10 (December 14, 2026) — Notification and layout fixes
- Fixed the Google Drive token status notification being suppressed during Kodi startup
- The boot notification now shows the actual Google Drive reauthorization date and waits for Kodi's GUI to finish loading
- The Google Drive boot notification now uses the add-on icon instead of the generic warning icon
- Google Drive access tokens now refresh automatically instead of failing with a "session expired" error after an hour
- Fixed the OAuth endpoint path so reconnecting a Google Drive account works
- Removed the unused Smashicon icon credit
- Credits version now reads the installed add-on version automatically
- Removed the upload bandwidth help button from the main menu
- Restored a dedicated Network and upload bandwidth settings category
- Expanded the upload bandwidth help into a large scrollable dialog and clarified that Settings must be reopened to apply slider changes

### Version 1.5.9 (December 13, 2026) — Remote connection reliability
- Fixed SMB connection state restoration, anonymous SMB URLs, and credential URL escaping
- Restored NFS mount setup and improved FTP passive-mode compatibility
- Limited Vercel OAuth deployments to Google OAuth changes committed to `main`
- Fixed Kodi addon-checker validation issues in metadata length and icon dimensions
- Reloaded the saved Google Drive token immediately after authorization, removing the need to reboot before the first backup
- Added automatic upload-speed testing and percentage-based bandwidth limiting for remote backups
- Improved upload-speed testing with three larger samples and reorganized network settings
- Added Google Drive token status checking with remaining access-token time and expiry warnings
- Added automatic Google Drive expiry notifications and seven-day test-mode refresh-token tracking for older token files
- Shows the reauthorization deadline on each Kodi boot and warns when less than 24 hours remain

### Version 1.5.8 (December 11, 2026) — Google Drive and usability release
- Added direct Google Drive storage with browser OAuth authentication and visual folder selection
- Added secure Vercel OAuth callback and disconnect/reconnect controls
- Fixed Google Drive remote backup listing, browsing, downloading, and restoring
- Added resumable Google Drive uploads with progress reporting
- Improved remote validation, loading states, scheduling controls, and both settings GUIs
- Added localized Google Drive labels and a new addon icon

### Version 1.5.7 (December 10, 2026) — HOTFIX
- Fixed runaway backup size: non-regular files (block/char devices, FIFOs, sockets) are now skipped instead of being streamed into the archive
- This specifically fixes Docker's `backingFsBlockDev`, which pointed at the raw `/storage` block device and could make a backup grow to the full partition size
- Fixed missed backups being suppressed after a failed or aborted attempt; only a fully completed backup counts, with retries on the next check

### Version 1.5.6 (November 26, 2026)
- Prevented backups from growing on every run by excluding the backup destination and accumulating directories (addon packages, caches, temp files, VCS metadata)
- Improved backup file collection for both single-file and directory backup items

### Version 1.5.5 (November 5, 2026)
- Fixed SFTP browser `..` navigation so it opens the actual parent directory instead of only changing the displayed path
- SFTP browsing can now move above the configured starting directory and select the correct absolute location
- Replaced the separate Local/Remote and Remote Type settings with one Storage Type selector
- Choose `Local`, `SMB`, `NFS`, `FTP`, `SFTP`, or `WebDAV` directly
- Existing configurations are migrated automatically to the equivalent storage type
- Refreshed the Kodi installation package and release documentation

### Version 1.5.4 (October 29, 2026)
- Fixed SFTP browser navigation so `..` lists the actual parent directory, including paths above the configured starting directory
- Simplified remote storage settings and improved absolute SFTP path handling

### Version 1.5.3 (October 28, 2026)
- Added SSH key authentication for SFTP remote backups, including optional passphrase
- Added interactive SFTP remote browsing
- Added built-in SFTP CLI backend for environments where paramiko cannot be imported
- Bundled paramiko and dependencies for common architectures
- Added toggle to use native Kodi dialogs instead of the custom GUI
- Fixed 720p custom skin scaling

### Version 1.5.2 (October 27, 2026)
- Added an optional Kodi video database backup to preserve resume positions and watch status
- Uses SQLite's online backup API for a consistent snapshot while Kodi is running, including WAL data
- Detects the MyVideos database version automatically and safely skips restore when an equal or newer version already exists

### Version 1.5.0 (April 12, 2026)
- Compared to 1.4.1.7
- Added fully custom GUI windows for dashboard, settings, backup browser, and dialogs
- Added concise per-setting help text in custom settings details panel
- Added optional backup summary popup setting after successful backup
- Added remote storage usage details in dashboard status when available
- Improved dashboard layout separation between guidance and system status
- Improved settings navigation reliability (single-step category movement, stable Up/Down behavior)
- Improved Remote Settings Test Connection output with cleaner, structured protocol reports
- Changed addon popups to consistently use custom GUI dialogs (with native fallback)
- Fixed duplicate settings popup trigger on Enter
- Fixed Credits entries to remain information-only and non-editable
- Improved WebDAV storage quota detection with additional fallback methods

### Version 1.4.1.1 (March 29, 2025)
- Fixed datetime parsing issue in scheduler
- Improved error handling for schedule time parsing

### Version 1.4.1 (March 29, 2025)
- Enhanced main menu UI with last backup and next scheduled backup information
- Improved menu layout with visual separation between actions and information

## 💻 Installation

### Method 1: Install via Repository (Recommended)
1. Download the [Nigel1992 Kodi Repository](https://github.com/Nigel1992/kodi-repository)
2. In Kodi, go to Add-ons → Install from zip file
3. Select the downloaded repository zip file
4. Go to Add-ons → Install from repository → Nigel1992 Repository → Program add-ons
5. Select and install LibreELEC Backupper

### Method 2: Direct Installation
1. Download the latest release from our [Releases Page](https://github.com/Nigel1992/service.libreelec.backupper/releases)
2. In Kodi, go to Add-ons → Install from zip file
3. Select the downloaded zip file
4. Configure your backup settings
5. You're ready to go!

## ⚙️ Configuration

### General Settings
- Choose backup location (local/remote)
- Configure remote storage details
- Set compression level
- Enable/configure backup rotation

### Backup Rotation
The backup rotation feature helps manage your backup files automatically. [Learn More](https://github.com/Nigel1992/service.libreelec.backupper/wiki/Backup-Rotation)

### Scheduling Options
- Set backup frequency (Daily/Weekly/Monthly)
- Choose preferred backup time
- Configure retention settings
- Enable reminder notifications

### Google Drive setup

> **Important while Google OAuth is in testing mode:** before connecting,
> send the Google account email address you will use to **thedjskywalker [at] gmail [dot] com**.
> That account must be added as an authorised test user in Google Cloud. You
> only need to send the address once; do not send your Google password or OAuth
> secret.

1. Select **Google Drive** as the storage type.
2. Choose **Manage Google Drive account** and open the displayed login link.
3. Complete the Google consent screen in any browser.
4. Choose **Select remote folder** and select the folder for backups.

Google Drive authentication is handled through the add-on’s secure OAuth
callback. No rclone installation, shell access, or manual remote configuration
is required.

### Search-friendly help

For setup and troubleshooting, see the [installation guide](https://github.com/Nigel1992/service.libreelec.backupper/wiki/Installation),
[configuration guide](https://github.com/Nigel1992/service.libreelec.backupper/wiki/Configuration),
[restore guide](https://github.com/Nigel1992/service.libreelec.backupper/wiki/Restore),
and [troubleshooting guide](https://github.com/Nigel1992/service.libreelec.backupper/wiki/Troubleshooting).
The addon supports Kodi 20 and newer on LibreELEC 10 and newer.

## Contributors

- [vche](https://github.com/vche) — SMB connection regression fix in [pull request #15](https://github.com/Nigel1992/service.libreelec.backupper/pull/15), incorporated in v1.5.9

## 💖 Support the Project

Need help or want to discuss LibreELEC Backupper? Join the [Discord community](https://discord.gg/9F2NZuydXT),
visit the [LibreELEC forum](https://forum.libreelec.tv/thread/29619-addon-libreelec-backup-automated-system-backup-solution/),
or [open a GitHub issue](https://github.com/Nigel1992/service.libreelec.backupper/issues).

I build this project in my free time and don't need donations for myself. If you'd like to give something back, I'd kindly ask you to donate to a charity of your choice instead — they need it far more than I do. If you still prefer to support me directly in private, thank you so much; it's genuinely appreciated, and I'll be happy to list you as a donor on GitHub and, where applicable, in a donors section of the project, as a small thank you.

[![Ko-Fi](https://img.shields.io/badge/Ko--Fi-Support%20me-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white)](https://ko-fi.com/nigel1992)
[![PayPal](https://img.shields.io/badge/PayPal-Donate-00457C?style=for-the-badge&logo=paypal&logoColor=white)](https://www.paypal.com/donate/?hosted_button_id=KYV9ARF99ZSCE)