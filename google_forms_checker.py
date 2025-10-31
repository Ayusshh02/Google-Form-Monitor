"""
Simple Google Forms status checker by parsing DOM content.
"""

import requests
from bs4 import BeautifulSoup
import re
import logging
from typing import Tuple, Dict
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class GoogleFormChecker:
    def __init__(self, form_url: str):
        """
        Initialize the Google Form checker.
        
        Args:
            form_url: The Google Form URL
        """
        self.form_url = form_url
        self.last_status = None
        
    def check_form_status(self) -> Tuple[bool, Dict]:
        """
        Check if Google Form is accepting responses by parsing DOM.
        
        Returns:
            Tuple of (is_accepting_responses, status_info)
        """
        try:
            # Get the form page
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            
            response = requests.get(self.form_url, headers=headers, timeout=10)
            response.raise_for_status()
            
            # Parse the HTML content
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Check for the "no longer accepting responses" message
            page_text = soup.get_text().lower()
            
            # Common phrases that indicate form is closed
            closed_phrases = [
                "no longer accepting responses",
                "this form is no longer accepting responses",
                "form has been closed",
                "responses are no longer being accepted",
                "form is not accepting responses"
            ]
            
            # Check if any closed phrase is found
            is_closed = any(phrase in page_text for phrase in closed_phrases)
            is_accepting = not is_closed
            
            # Try to extract form title
            title_element = soup.find('title')
            form_title = title_element.text.strip() if title_element else "Google Form"
            
            # Create status info
            status_info = {
                'title': form_title,
                'url': self.form_url,
                'is_accepting': is_accepting,
                'status': 'OPEN' if is_accepting else 'CLOSED',
                'checked_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'http_status': response.status_code
            }
            
            logger.info(f"Form '{form_title}' status: {'OPEN' if is_accepting else 'CLOSED'}")
            return is_accepting, status_info
            
        except requests.RequestException as e:
            logger.error(f"Error fetching form: {e}")
            return False, {
                'error': f'Network error: {str(e)}',
                'url': self.form_url,
                'is_accepting': False,
                'status': 'ERROR',
                'checked_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            return False, {
                'error': f'Parsing error: {str(e)}',
                'url': self.form_url,
                'is_accepting': False,
                'status': 'ERROR',
                'checked_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
    
    def has_status_changed(self, current_status: bool) -> bool:
        """
        Check if form status has changed since last check.
        
        Args:
            current_status: Current form accepting status
            
        Returns:
            True if status changed, False otherwise
        """
        if self.last_status is None:
            self.last_status = current_status
            return True  # First check always considered a change
            
        if self.last_status != current_status:
            logger.info(f"Status change detected: {self.last_status} -> {current_status}")
            self.last_status = current_status
            return True
            
        return False


def test_checker():
    """Test the form checker with a sample URL."""
    # Replace with your actual form URL
    test_url = "https://docs.google.com/forms/d/13ay9pk8qsd8uQNtJOIMi7jwBzeYBtDDm5XWQivEnasU/viewform?edit_requested=true"
    
    checker = GoogleFormChecker(test_url)
    is_accepting, info = checker.check_form_status()
    
    print(f"\nForm Status Check Results:")
    print(f"- Title: {info.get('title', 'Unknown')}")
    print(f"- Status: {info.get('status', 'Unknown')}")
    print(f"- Accepting Responses: {is_accepting}")
    print(f"- Checked at: {info.get('checked_at', 'Unknown')}")
    
    if 'error' in info:
        print(f"- Error: {info['error']}")


if __name__ == "__main__":
    test_checker()
