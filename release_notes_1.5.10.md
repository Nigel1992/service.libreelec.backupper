# LibreELEC Backupper 1.5.10

Released 2026-12-14.

## Google Drive

- Fixed the Google Drive token status notification being suppressed during Kodi startup.
- The boot notification now shows the actual Google Drive reauthorization date and waits for Kodi's GUI to finish loading.
- The Google Drive boot notification now uses the add-on icon instead of the generic warning icon.
- Google Drive access tokens now refresh automatically instead of failing with a "session expired" error after an hour.
- Fixed the OAuth endpoint path so reconnecting a Google Drive account works.

## Add-on UI and settings

- Removed the unused Smashicon icon credit.
- Credits now read the installed add-on version automatically.
- Removed the upload bandwidth help button from the main menu.
- Restored a dedicated Network and upload bandwidth settings category.
- Expanded the upload bandwidth help into a large scrollable dialog and clarified that Settings must be reopened to apply slider changes.

## Notes

- Google OAuth is still in testing mode, so Google may require reauthorization about every 7 days until the consent screen is published.
