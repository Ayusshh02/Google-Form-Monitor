"""
Simple Google Form monitoring script with Pushbullet notifications only.
"""

import os
import time
import schedule
import logging
from datetime import datetime, timedelta
from dotenv import load_dotenv

from google_forms_checker import GoogleFormChecker
from pushbullet_notifications import PushbulletNotifier

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class SimpleFormMonitor:
    def __init__(self, config_file: str = '.env'):
        """Initialize the simple form monitor."""
        # Load configuration
        load_dotenv(config_file)
        
        # Get required configuration
        self.form_url = os.getenv('FORM_URL')
        pushbullet_api_key = os.getenv('PUSHBULLET_API_KEY')
        
        if not self.form_url:
            raise ValueError("FORM_URL must be set in .env file")
        if not pushbullet_api_key:
            raise ValueError("PUSHBULLET_API_KEY must be set in .env file")
        
        # Initialize components
        self.checker = GoogleFormChecker(self.form_url)
        self.notifier = PushbulletNotifier(pushbullet_api_key)
        
        # Monitoring settings
        self.check_interval = int(os.getenv('CHECK_INTERVAL_MINUTES', 5))
        self.notification_cooldown = int(os.getenv('NOTIFICATION_COOLDOWN_MINUTES', 30))
        self.last_notification_time = None
        
        logger.info(f"✅ Form Monitor initialized")
        logger.info(f"📋 Form URL: {self.form_url}")
        logger.info(f"⏱️ Check interval: {self.check_interval} minutes")
        logger.info(f"🔇 Notification cooldown: {self.notification_cooldown} minutes")
    
    def check_form_once(self) -> bool:
        """Check form status once and send notification if needed."""
        try:
            logger.info("🔍 Checking form status...")
            
            # Check current status
            is_accepting, form_info = self.checker.check_form_status()
            
            # Check if status has changed
            status_changed = self.checker.has_status_changed(is_accepting)
            
            if status_changed:
                status_text = 'OPEN' if is_accepting else 'CLOSED'
                logger.info(f"🚨 Status change detected! Form is now: {status_text}")
                
                # Check notification cooldown
                if self._should_send_notification():
                    success = self.notifier.send_notification(form_info, status_changed=True)
                    if success:
                        self.last_notification_time = datetime.now()
                        logger.info("📱 Pushbullet notification sent successfully")
                    else:
                        logger.error("❌ Failed to send notification")
                else:
                    logger.info("⏸️ Notification skipped due to cooldown period")
            else:
                status_text = 'OPEN' if is_accepting else 'CLOSED'
                logger.info(f"➡️ Form status unchanged: {status_text}")
            
            return True
            
        except Exception as e:
            logger.error(f"💥 Error during form check: {e}")
            return False
    
    def _should_send_notification(self) -> bool:
        """Check if enough time has passed since last notification."""
        if self.last_notification_time is None:
            return True
        
        time_since_last = datetime.now() - self.last_notification_time
        cooldown_period = timedelta(minutes=self.notification_cooldown)
        
        return time_since_last >= cooldown_period
    
    def start_monitoring(self):
        """Start continuous monitoring with scheduled checks."""
        logger.info("🚀 Starting continuous form monitoring...")
        
        # Schedule the check
        schedule.every(self.check_interval).minutes.do(self.check_form_once)
        
        # Do an initial check
        logger.info("🎬 Performing initial form check...")
        self.check_form_once()
        
        logger.info("📱 Monitor is running! Press Ctrl+C to stop.")
        
        # Main monitoring loop
        try:
            while True:
                schedule.run_pending()
                time.sleep(30)  # Check schedule every 30 seconds
                
        except KeyboardInterrupt:
            logger.info("✋ Monitoring stopped by user")
        except Exception as e:
            logger.error(f"💥 Monitoring error: {e}")
    
    def test_setup(self) -> bool:
        """Test the monitor setup."""
        logger.info("🧪 Testing monitor setup...")
        
        # Test form checking
        logger.info("1️⃣ Testing form checker...")
        try:
            is_accepting, form_info = self.checker.check_form_status()
            status_text = 'OPEN' if is_accepting else 'CLOSED'
            logger.info(f"   ✅ Form checker working. Current status: {status_text}")
            logger.info(f"   📋 Form title: {form_info.get('title', 'Unknown')}")
        except Exception as e:
            logger.error(f"   ❌ Form checker failed: {e}")
            return False
        
        # Test Pushbullet
        logger.info("2️⃣ Testing Pushbullet notifications...")
        try:
            success = self.notifier.test_notification()
            if success:
                logger.info("   ✅ Pushbullet notification sent - check your phone!")
            else:
                logger.error("   ❌ Pushbullet test failed")
                return False
        except Exception as e:
            logger.error(f"   ❌ Pushbullet test failed: {e}")
            return False
        
        logger.info("🎉 All tests passed! Monitor is ready to use.")
        return True


def main():
    """Main entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(description='Simple Google Form Status Monitor')
    parser.add_argument('--test', action='store_true', help='Test setup and exit')
    parser.add_argument('--check-once', action='store_true', help='Check form once and exit')
    parser.add_argument('--config', default='.env', help='Path to config file (default: .env)')
    
    args = parser.parse_args()
    
    try:
        # Initialize monitor
        monitor = SimpleFormMonitor(args.config)
        
        if args.test:
            # Test setup
            success = monitor.test_setup()
            return 0 if success else 1
            
        elif args.check_once:
            # Single check
            success = monitor.check_form_once()
            return 0 if success else 1
            
        else:
            # Continuous monitoring
            monitor.start_monitoring()
            return 0
            
    except Exception as e:
        logger.error(f"💥 Failed to start monitor: {e}")
        return 1


if __name__ == "__main__":
    exit(main())
