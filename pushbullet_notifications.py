"""
Simple Pushbullet notification system for Google Form status changes.
Uses direct API calls instead of the pushbullet.py library for better compatibility.
"""

import logging
import requests
import json
from datetime import datetime
from typing import Dict, Tuple

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class PushbulletNotifier:
    def __init__(self, api_key: str):
        """
        Initialize Pushbullet notifier.
        
        Args:
            api_key: Pushbullet API key
        """
        self.api_key = api_key
        self.headers = {
            'Access-Token': self.api_key,
            'Content-Type': 'application/json'
        }
        
        if self.api_key:
            try:
                # Test the API key by getting user info
                response = requests.get('https://api.pushbullet.com/v2/users/me', headers=self.headers)
                if response.status_code == 200:
                    logger.info("Pushbullet initialized successfully")
                else:
                    logger.error(f"Failed to initialize Pushbullet: {response.status_code} - {response.text}")
                    raise Exception(f"API Error: {response.status_code} - {response.text}")
            except Exception as e:
                logger.error(f"Failed to initialize Pushbullet: {e}")
                raise
    
    def send_notification(self, form_info: Dict, status_changed: bool = True) -> bool:
        """
        Send notification via Pushbullet.
        
        Args:
            form_info: Form information dictionary
            status_changed: Whether this is a status change notification
            
        Returns:
            True if notification was sent successfully
        """
        if not self.api_key:
            logger.error("Pushbullet not initialized")
            return False
        
        title, body = self._create_notification_content(form_info, status_changed)
        
        try:
            # Create the push note payload
            payload = {
                'type': 'note',
                'title': title,
                'body': body
            }
            
            # Send the push notification
            response = requests.post(
                'https://api.pushbullet.com/v2/pushes',
                headers=self.headers,
                data=json.dumps(payload)
            )
            
            if response.status_code == 200:
                logger.info("Pushbullet notification sent successfully")
                return True
            else:
                logger.error(f"Failed to send notification: {response.status_code} - {response.text}")
                return False
                
        except Exception as e:
            logger.error(f"Failed to send Pushbullet notification: {e}")
            return False
    
    def _create_notification_content(self, form_info: Dict, status_changed: bool) -> Tuple[str, str]:
        """Create notification title and body content."""
        form_title = form_info.get('title', 'Google Form')
        is_accepting = form_info.get('is_accepting', False)
        checked_at = form_info.get('checked_at', 'Unknown time')
        
        if status_changed:
            if is_accepting:
                title = "🟢 Google Form is NOW OPEN!"
                body = f"Form: {form_title}\n\nThe form is now accepting responses!\n\nChecked at: {checked_at}\nURL: {form_info.get('url', 'N/A')}"
            else:
                title = "🔴 Google Form is NOW CLOSED"
                body = f"Form: {form_title}\n\nThe form is no longer accepting responses.\n\nChecked at: {checked_at}\nURL: {form_info.get('url', 'N/A')}"
        else:
            status = "OPEN" if is_accepting else "CLOSED"
            title = f"📋 Form Status: {status}"
            status_emoji = "🟢" if is_accepting else "🔴"
            body = f"Form: {form_title}\n\nStatus: {status_emoji} {status}\nChecked at: {checked_at}\nURL: {form_info.get('url', 'N/A')}"
        
        return title, body
    
    def test_notification(self) -> bool:
        """Test Pushbullet notification."""
        test_title = "🧪 Google Form Monitor Test"
        test_body = f"This is a test notification sent at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\nIf you received this, Pushbullet is working correctly! 🎉"
        
        try:
            # Create the push note payload
            payload = {
                'type': 'note',
                'title': test_title,
                'body': test_body
            }
            
            # Send the push notification
            response = requests.post(
                'https://api.pushbullet.com/v2/pushes',
                headers=self.headers,
                data=json.dumps(payload)
            )
            
            if response.status_code == 200:
                logger.info("Test notification sent successfully")
                return True
            else:
                logger.error(f"Test notification failed: {response.status_code} - {response.text}")
                return False
                
        except Exception as e:
            logger.error(f"Test notification failed: {e}")
            return False


if __name__ == "__main__":
    import os
    from dotenv import load_dotenv
    
    load_dotenv()
    api_key = os.getenv('PUSHBULLET_API_KEY')
    
    if not api_key:
        print("❌ PUSHBULLET_API_KEY not found in .env file")
        exit(1)
    
    try:
        notifier = PushbulletNotifier(api_key)
        success = notifier.test_notification()
        
        if success:
            print("✅ Pushbullet test notification sent successfully!")
        else:
            print("❌ Failed to send test notification")
            
    except Exception as e:
        print(f"❌ Error: {e}")
