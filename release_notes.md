# LibreELEC Backupper Release Notes

## Latest Release: 1.5.11 (2026-12-22) — HOTFIX: Scheduler, remote validation, and duplicate-run fixes

- Fixed recurring scheduled backups and catch-up for the latest missed occurrence
- Made reminders follow the configured schedule and include the missed occurrence date
- Checks remote destinations can upload and remove a temporary file before building a backup
- Verifies remote uploads against the exact completed file size and retries incomplete transfers up to three times
- Rejects incomplete Google Drive resumable uploads instead of accepting a final HTTP 308 response
- Reports actionable scheduled failure reasons, including expired Google Drive authorization
- Prevents manual and scheduled backups from running concurrently and records manual backup state
- Retries failed scheduled backups after 15 minutes; each retry builds a fresh backup and restarts the upload
- Manual failures retry only when a scheduled backup is due; scheduled retries rebuild the backup after the 15-minute cooldown
- Includes the Test Connection dialog and backup rotation fixes from the previous 1.5.11 notes

- Fixed the Test Connection result dialog appearing behind the add-on main menu
- Fixed backup rotation not recognizing Google Drive backups; it now lists Drive files, orders them by `modifiedTime`, and deletes by file ID
- Corrected SMB/NFS rotation to inspect the actual remote location instead of the local staging folder
- Made rotation consistent across local, SMB, NFS, FTP, SFTP, WebDAV, and Google Drive, and protected the newly created backup
- Fixed Keep Both Ends rotation with odd limits, including a limit of one

## Release: 1.5.10 (2026-12-14) — Notification, credits, and settings layout fixes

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

## Release: 1.5.9 (2026-12-13) — Remote reliability, bandwidth control, and Google Drive status

- Fixed SMB connection-state restoration, anonymous SMB URLs, and escaping of SMB credentials containing special characters
- Restored NFS mount setup and improved FTP passive-mode compatibility
- Reloaded Google Drive tokens immediately after OAuth, so the first backup works without restarting Kodi
- Added Google Drive account management with reconnect/disconnect controls
- Added Google Drive access-token status, automatic refresh handling, and reauthorization tracking for older test-mode token files
- Shows a Google Drive reauthorization status notification once per Kodi boot and warns when less than 24 hours remain
- Added upload-speed measurement with visible progress and percentage-based upload bandwidth limiting for Google Drive, SMB, NFS, FTP, SFTP, and WebDAV
- Organised network/upload settings and made the selected bandwidth percentage apply when settings are closed
- Removed the duplicate successful-connection popup and added clearer colour-coded main-menu actions
- Fixed Kodi add-on checker validation issues in metadata length and icon dimensions
- Restricted Vercel OAuth deployments to relevant Google OAuth changes committed to `main`

## Release: 1.5.8 (2026-12-11) — Google Drive and usability release

- Added direct Google Drive storage with browser OAuth authentication, folder selection, resumable uploads, progress reporting, browsing, and restore support
- Added secure Vercel OAuth callback and reconnect/disconnect controls
- Improved remote validation, loading states, scheduling controls, settings GUIs, and localized Google Drive labels
- Added the new add-on icon

## Release: 1.5.7 (2026-12-10) — HOTFIX

- Fixed runaway backup size: non-regular files (block/char devices, FIFOs, sockets) are now skipped instead of being streamed into the archive
- This specifically fixes Docker's `backingFsBlockDev`, which points at the raw `/storage` block device and could grow a backup to the full partition size
- Fixed missed backups being suppressed after a failed or aborted attempt; only a fully completed backup counts, and failed attempts retry on the next check

## Previous Release: 1.5.6 (2026-11-26)

- Prevented backups from growing on every run by excluding the backup destination and accumulating directories (addon packages, caches, temp files, VCS metadata)
- Improved backup file collection for both single-file and directory backup items

## Previous Release: 1.5.0 (Compared to 1.4.1.7)

- New custom GUI windows for dashboard, settings, backup browser, and dialogs (1080i/720p)
- New per-setting help text and read-only Credits handling in custom settings
- New optional post-backup summary popup setting
- New remote storage usage status details in dashboard (with fallback detection)
- Improved navigation reliability in custom settings (single-step category switching)
- Improved dashboard layout clarity by separating guidance and system status sections
- Improved Remote Settings Test Connection output with cleaner, structured per-protocol reports
- Changed popup handling to consistently use custom GUI dialogs with native fallback
- Fixed duplicate Enter popup activation and Credits editability edge cases
- Improved WebDAV storage-size detection with multiple quota fallback methods

## Release Note Files

- [release_notes_1.5.11.md](release_notes_1.5.11.md)
- [release_notes_1.5.10.md](release_notes_1.5.10.md)
- [release_notes_1.5.9.md](release_notes_1.5.9.md)
- [release_notes_1.5.7.md](release_notes_1.5.7.md)
- [release_notes_1.5.6.md](release_notes_1.5.6.md)
- [release_notes_1.5.2.md](release_notes_1.5.2.md)
- [release_notes_1.5.0.md](release_notes_1.5.0.md)
- [release_notes_1.4.1.7.md](release_notes_1.4.1.7.md)
- [release_notes_1.4.1.6.md](release_notes_1.4.1.6.md)
- [release_notes_1.4.1.5.md](release_notes_1.4.1.5.md)
- [release_notes_1.4.1.3.md](release_notes_1.4.1.3.md)
- [release_notes_1.4.1.2.md](release_notes_1.4.1.2.md)
- [release_notes_1.3.0.md](release_notes_1.3.0.md)
- [release_notes_1.2.1.1.md](release_notes_1.2.1.1.md)
- [release_notes_1.2.1.md](release_notes_1.2.1.md)
