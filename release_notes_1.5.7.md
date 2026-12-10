# LibreELEC Backupper Release Notes - 1.5.7 (2026-12-10) HOTFIX

This is a hotfix release for two issues that could prevent backups from working correctly.

## Fixed

- **Runaway backup size:** The backup now only archives regular files. Block devices, character devices, FIFOs and sockets are skipped instead of being read into the ZIP.
  - This specifically fixes Docker's `backingFsBlockDev` device node, which points at the raw `/storage` block device. Backing it up streamed the entire partition into the archive, so the ZIP grew far beyond the reported backup size (potentially up to the full disk size).
- **Missed backups skipped after a failure:** A failed or aborted backup attempt is no longer treated as a completed backup.
  - Only a fully completed backup (`last_backup`) suppresses the missed-backup retry.
  - A failed/aborted attempt is retried on the next scheduler check (about once per minute), with a short cooldown to avoid retrying in the same second.
