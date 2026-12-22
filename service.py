#!/usr/bin/python3
# -*- coding: utf-8 -*-

import os
import sys
import threading
import xbmc
import xbmcaddon
import xbmcvfs
from datetime import datetime, timedelta, time
from resources.lib.backup_utils import BackupAlreadyRunningError, BackupManager
from resources.lib.google_drive import GoogleDrive

ADDON = xbmcaddon.Addon()
ADDON_ID = ADDON.getAddonInfo('id')
ADDON_NAME = ADDON.getAddonInfo('name')
ADDON_PATH = xbmcvfs.translatePath(ADDON.getAddonInfo('path'))
ADDON_DATA_PATH = xbmcvfs.translatePath(ADDON.getAddonInfo('profile'))
LAST_BACKUP_FILE = os.path.join(ADDON_DATA_PATH, 'last_backup.txt')
LAST_ATTEMPT_FILE = os.path.join(ADDON_DATA_PATH, 'last_attempt.txt')

# Delay retries after failed attempts to prevent repeated runs and notifications.
MISSED_RETRY_COOLDOWN_MINUTES = 15

# Log function
def log(message, level=xbmc.LOGINFO):
    xbmc.log(f'{ADDON_ID}: {message}', level)

def get_last_backup_time():
    """Get the last backup time from file"""
    if os.path.exists(LAST_BACKUP_FILE):
        try:
            with open(LAST_BACKUP_FILE, 'r') as f:
                last_backup_str = f.read().strip()
                return datetime.strptime(last_backup_str, '%Y-%m-%d %H:%M:%S')
        except:
            return None
    return None

def get_last_attempt_time():
    """Get the last backup attempt time from file"""
    if os.path.exists(LAST_ATTEMPT_FILE):
        try:
            with open(LAST_ATTEMPT_FILE, 'r') as f:
                last_attempt_str = f.read().strip()
                return datetime.strptime(last_attempt_str, '%Y-%m-%d %H:%M:%S')
        except:
            return None
    return None

def check_reminders(current_time, schedule_time, schedule_type):
    """Check if we should show any reminder notifications"""
    # Don't show reminders if scheduler is disabled
    if not ADDON.getSettingBool('enable_scheduler'):
        return False, None
    
    if not ADDON.getSettingBool('enable_reminders'):
        return False, None

    now = current_time.replace(second=0, microsecond=0)
    target_time = datetime.combine(now.date(), schedule_time)

    if schedule_type == 1:  # Weekly
        schedule_day = ADDON.getSettingInt('schedule_day')
        target_time += timedelta(days=(schedule_day - now.weekday()) % 7)
        if target_time <= now:
            target_time += timedelta(days=7)
    elif schedule_type == 2:  # Monthly
        schedule_date = ADDON.getSettingInt('schedule_date') + 1
        target_time = target_time.replace(day=schedule_date)
        if target_time <= now:
            if target_time.month == 12:
                target_time = target_time.replace(year=target_time.year + 1, month=1)
            else:
                target_time = target_time.replace(month=target_time.month + 1)
    elif target_time <= now:  # Daily
        target_time += timedelta(days=1)

    time_diff = int((target_time - now).total_seconds() // 60)

    # Check each reminder interval
    if time_diff == 60 and ADDON.getSettingBool('reminder_1hour'):
        return True, 60
    elif time_diff == 30 and ADDON.getSettingBool('reminder_30min'):
        return True, 30
    elif time_diff == 10 and ADDON.getSettingBool('reminder_10min'):
        return True, 10
    elif time_diff == 1 and ADDON.getSettingBool('reminder_1min'):
        return True, 1

    return False, None

def get_latest_scheduled_time(current_time, schedule_time, schedule_type):
    """Return the most recent scheduled occurrence at or before current_time."""
    now = current_time.replace(second=0, microsecond=0)
    scheduled_time = datetime.combine(now.date(), schedule_time)

    if schedule_type == 0:  # Daily
        if scheduled_time > now:
            scheduled_time -= timedelta(days=1)
    elif schedule_type == 1:  # Weekly
        schedule_day = ADDON.getSettingInt('schedule_day')
        scheduled_time += timedelta(days=(schedule_day - now.weekday()) % 7)
        if scheduled_time > now:
            scheduled_time -= timedelta(days=7)
    elif schedule_type == 2:  # Monthly
        schedule_date = ADDON.getSettingInt('schedule_date') + 1
        scheduled_time = scheduled_time.replace(day=schedule_date)
        if scheduled_time > now:
            if scheduled_time.month == 1:
                scheduled_time = scheduled_time.replace(year=scheduled_time.year - 1, month=12)
            else:
                scheduled_time = scheduled_time.replace(month=scheduled_time.month - 1)
    else:
        raise ValueError(f"Unsupported schedule type: {schedule_type}")

    return scheduled_time

def should_run_backup():
    """Check if it's time to run a scheduled backup"""
    if not ADDON.getSettingBool('enable_scheduler'):
        return False, False, None, False, False, None

    current_time = datetime.now()
    try:
        schedule_time_str = ADDON.getSetting('schedule_time')
        if not schedule_time_str:
            log("No schedule time set", xbmc.LOGWARNING)
            return False, False, None, False, False, None
            
        # Parse time string manually to avoid datetime.strptime issues
        hours, minutes = map(int, schedule_time_str.split(':'))
        schedule_time = time(hours, minutes)
    except (ValueError, TypeError) as e:
        log(f"Error parsing schedule time: {str(e)}", xbmc.LOGERROR)
        return False, False, None, False, False, None

    schedule_type = ADDON.getSettingInt('schedule_type')  # 0=Daily, 1=Weekly, 2=Monthly
    run_missed = ADDON.getSettingBool('run_missed_backups')

    # Get last backup and attempt times
    last_backup = get_last_backup_time()
    last_attempt = get_last_attempt_time()

    try:
        scheduled_time = get_latest_scheduled_time(current_time, schedule_time, schedule_type)
    except (ValueError, TypeError) as e:
        log(f"Error calculating scheduled backup time: {str(e)}", xbmc.LOGERROR)
        return False, False, None, False, False, None

    # Check for reminders
    should_remind, reminder_minutes = check_reminders(current_time, schedule_time, schedule_type)

    # Return tuple of (should_run, is_missed, missed_date, show_warning, should_remind, reminder_minutes)
    def check_result(should_run, is_missed=False, missed_date=None, show_warning=False, should_remind=False, reminder_minutes=None):
        return (should_run, is_missed, missed_date, show_warning, should_remind, reminder_minutes)

    # After a failed/aborted attempt, wait before retrying so a broken backup
    # does not retry every minute.
    if (last_attempt and last_attempt != last_backup and last_attempt >= scheduled_time
            and (current_time - last_attempt) < timedelta(minutes=MISSED_RETRY_COOLDOWN_MINUTES)):
        return check_result(False, should_remind=should_remind, reminder_minutes=reminder_minutes)

    # The latest scheduled occurrence can be in the past even when today's
    # schedule time is still ahead (for example after downtime overnight).
    if last_backup and last_backup >= scheduled_time:
        return check_result(False, should_remind=should_remind, reminder_minutes=reminder_minutes)

    now_minute = current_time.replace(second=0, microsecond=0)
    if now_minute == scheduled_time:
        return check_result(True)

    if run_missed and scheduled_time < now_minute:
        return check_result(True, True, scheduled_time.date())

    return check_result(False, should_remind=should_remind, reminder_minutes=reminder_minutes)

def notify_google_drive_token_status():
    """Show the Google Drive token status once Kodi's GUI is ready.

    Kodi can start service add-ons before the notification window exists. If the
    notification is sent too early it is silently dropped, so wait for the home
    window first. This runs in its own thread to avoid delaying the scheduler.
    """
    monitor = xbmc.Monitor()
    for _ in range(30):
        if monitor.abortRequested():
            return
        if xbmc.getCondVisibility('Window.IsActive(home)'):
            break
        if monitor.waitForAbort(1):
            return

    # Give Kodi's GUI a few seconds to finish initializing even if the home
    # window is already active. Notifications sent this early can be dropped
    # while the skin is still loading.
    if monitor.waitForAbort(8):
        return

    try:
        drive = GoogleDrive()
        if not drive.token:
            log("Google Drive token not found; skipping boot status notification", xbmc.LOGINFO)
            return
        log("Checking Google Drive token status on boot", xbmc.LOGINFO)
        drive.notify_token_status()
        log("Google Drive boot token status check complete", xbmc.LOGINFO)
    except Exception as exc:
        log("Google Drive token status check failed: %s" % exc, xbmc.LOGWARNING)

def main():
    """Main service function - runs in the background"""
    # Initialize backup manager
    backup_manager = BackupManager()
    
    # Main service loop
    monitor = xbmc.Monitor()
    last_check = datetime.now()
    
    # Log service start
    log("Service started", xbmc.LOGINFO)

    # Keep the credits menu in sync with the installed add-on metadata.
    try:
        ADDON.setSetting('author', 'Nigel1992')
        ADDON.setSetting('version', ADDON.getAddonInfo('version'))
    except Exception as exc:
        log("Unable to update credits information: %s" % exc, xbmc.LOGWARNING)

    # Report Google Drive reauthorization status once per Kodi boot, after the
    # GUI is ready. Keep this isolated so a missing/corrupt token can never
    # prevent the service from starting or scheduling backups.
    threading.Thread(target=notify_google_drive_token_status, daemon=True).start()
    
    # Main loop
    while not monitor.abortRequested():
        current_time = datetime.now()
        
        # Check scheduler every minute
        if (current_time - last_check).total_seconds() >= 60:
            should_run, is_missed, missed_date, show_warning, should_remind, reminder_minutes = should_run_backup()
            
            if should_remind:
                # Calculate string ID based on reminder time
                if reminder_minutes == 1:
                    time_msg = ADDON.getLocalizedString(32104)  # 1 minute reminder
                elif reminder_minutes == 10:
                    time_msg = ADDON.getLocalizedString(32103)  # 10 minute reminder
                elif reminder_minutes == 30:
                    time_msg = ADDON.getLocalizedString(32102)  # 30 minute reminder
                else:
                    time_msg = ADDON.getLocalizedString(32101)  # 1 hour reminder
                backup_manager.notify(time_msg, persistent=False)
            elif should_run:
                if is_missed:
                    # Format the missed date
                    date_str = missed_date.strftime('%Y-%m-%d')
                    missed_message = ADDON.getLocalizedString(32099) % date_str
                    log(missed_message, xbmc.LOGINFO)
                    backup_manager.notify(missed_message, persistent=True)
                else:
                    # Starting backup now
                    log(ADDON.getLocalizedString(32087), xbmc.LOGINFO)
                    backup_manager.notify(ADDON.getLocalizedString(32087), persistent=True)
                
                try:
                    # Run the backup
                    success, message = backup_manager.create_backup(backup_name='scheduled')
                    
                    if success:
                        log(ADDON.getLocalizedString(32088), xbmc.LOGINFO)
                    else:
                        error_msg = f"{ADDON.getLocalizedString(32089)}: {message}"
                        log(error_msg, xbmc.LOGERROR)
                        backup_manager.notify(error_msg, persistent=True)
                except BackupAlreadyRunningError as e:
                    log(f"Scheduled backup skipped: {e}", xbmc.LOGINFO)
                except Exception as e:
                    error_msg = f"{ADDON.getLocalizedString(32089)}: {str(e)}"
                    log(error_msg, xbmc.LOGERROR)
                    backup_manager.notify(error_msg, persistent=True)
            last_check = current_time
        
        # Sleep for 30 seconds before checking again
        if monitor.waitForAbort(30):
            # Abort was requested while waiting
            break
    
    log("Service stopped", xbmc.LOGINFO)

if __name__ == '__main__':
    log("Starting service.py", xbmc.LOGINFO)
    main() 
