# LibreELEC Backupper 1.5.11

Released 2026-12-22. HOTFIX.

## Scheduling and duplicate prevention

- Fixed recurring daily, weekly, and monthly scheduled backups, including catch-up for the latest missed occurrence.
- Made reminders follow the configured schedule and show the date of a missed occurrence.
- Prevents manual and scheduled backup requests from running concurrently.
- Records manual backup attempts and successful backups in shared scheduler state.
- Retries failed scheduled backups after a 15-minute cooldown.

## Remote uploads and failures

- Checks remote destinations can upload and remove a temporary file before creating a backup.
- Verifies each remote upload against the exact completed file size and retries incomplete transfers up to three times.
- Treats a final Google Drive `308 Resume Incomplete` response as a failed upload rather than success.
- Scheduled failure notifications now include actionable reasons, including expired Google Drive authorization.
- Each retry within an upload reuses the locally generated archive; incomplete remote files are removed when their partial size can be confirmed.
- A failed scheduled upload is retried as a fresh backup and upload after the cooldown.
- A failed manual upload is retried only when a scheduled backup is due.

## Test Connection and backup rotation

- Fixed the Test Connection result dialog appearing behind the add-on main menu.
- Settings actions now let the launched script own the UI, and the redundant pre-test progress dialog was removed.
- Fixed rotation not recognizing Google Drive backups. Drive backups are now listed through the Drive API and ordered by `modifiedTime`.
- Drive files are deleted by file ID, avoiding ambiguity when names are duplicated.
- Corrected SMB/NFS rotation to inspect the actual remote destination instead of the local staging folder.
- Rotation now uses the same backup-file rules for every supported storage type and protects the backup that was just created.
- Fixed Keep Both Ends rotation with odd backup limits, including a limit of one.

## Notes

- Restart Kodi after installing this update so the new script code is loaded.
- Manually named ZIP archives outside the `backup_` and `libreelec_backup_` naming patterns are still ignored by rotation, as they are by restore browsing.
