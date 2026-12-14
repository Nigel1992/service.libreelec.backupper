# LibreELEC Backupper 1.5.11

Released 2026-12-14.

## Test Connection

- Fixed the Test Connection result dialog appearing behind the add-on main menu.
- Settings actions now let the launched script own the UI, and the redundant pre-test progress dialog was removed.

## Backup rotation

- Fixed rotation not recognizing Google Drive backups. Drive backups are now listed through the Drive API and ordered by `modifiedTime`.
- Drive files are deleted by file ID, avoiding ambiguity when names are duplicated.
- Corrected SMB/NFS rotation to inspect the actual remote destination instead of the local staging folder.
- Rotation now uses the same backup-file rules for every supported storage type and protects the backup that was just created.
- Fixed Keep Both Ends rotation with odd backup limits, including a limit of one.

## Notes

- Restart Kodi after installing this update so the new script code is loaded.
- Manually named ZIP archives outside the `backup_` and `libreelec_backup_` naming patterns are still ignored by rotation, as they are by restore browsing.
