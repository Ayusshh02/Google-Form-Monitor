# Simple Google Form Monitor 📋📱

A lightweight Python application that monitors your Google Form and sends **Pushbullet notifications** to your phone when the form status changes (opens/closes for responses).

## Features ✨

- **📱 Pushbullet notifications only** - Clean, simple, and reliable
- **🤖 Smart DOM monitoring** - Checks for "no longer accepting responses" message
- **⏰ Configurable intervals** - Set how often to check (default: 5 minutes)
- **🔇 Anti-spam cooldown** - Prevents notification spam (default: 30 minutes)
- **🚀 Easy setup** - Just 3 configuration values needed

## Quick Start 🚀

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Get Pushbullet API Key

1. Install Pushbullet app on your phone
2. Create account at [pushbullet.com](https://pushbullet.com)
3. Go to Settings → Account → Create Access Token
4. Copy the API key

### 3. Configure

Edit `.env` with your details:

```ini
# Your Google Form URL (REQUIRED)
FORM_URL=https://docs.google.com/forms/d/your_form_id/viewform

# Your Pushbullet API key (REQUIRED)
PUSHBULLET_API_KEY=your_pushbullet_api_key_here

# Optional: Monitoring settings
CHECK_INTERVAL_MINUTES=5
NOTIFICATION_COOLDOWN_MINUTES=30
```

### 4. Test & Run

```bash
# Test everything works
python simple_monitor.py --test

# Start monitoring
python simple_monitor.py
```

## Usage 💡

### Commands

```bash
# Start continuous monitoring
python simple_monitor.py

# Test setup (sends test notification)
python simple_monitor.py --test

# Check form status once
python simple_monitor.py --check-once
```

### What You'll See

**When monitoring starts:**
```
✅ Form Monitor initialized
📋 Form URL: https://docs.google.com/forms/...
⏱️ Check interval: 5 minutes
🔇 Notification cooldown: 30 minutes
🚀 Starting continuous form monitoring...
🎬 Performing initial form check...
🔍 Checking form status...
➡️ Form status unchanged: OPEN
📱 Monitor is running! Press Ctrl+C to stop.
```

**When form status changes:**
```
🔍 Checking form status...
🚨 Status change detected! Form is now: CLOSED
📱 Pushbullet notification sent successfully
```

### Notifications You'll Receive

**Form Opens:**
> 🟢 **Google Form is NOW OPEN!**
> 
> Form: Your Form Name
> 
> The form is now accepting responses!
> 
> Checked at: 2025-08-16 13:15:30
> URL: https://docs.google.com/forms/...

**Form Closes:**
> 🔴 **Google Form is NOW CLOSED**
> 
> Form: Your Form Name
> 
> The form is no longer accepting responses.
> 
> Checked at: 2025-08-16 13:15:30
> URL: https://docs.google.com/forms/...

## Configuration ⚙️

| Variable | Required | Description | Default |
|----------|----------|-------------|---------|
| `FORM_URL` | ✅ Yes | Your Google Form URL | - |
| `PUSHBULLET_API_KEY` | ✅ Yes | Your Pushbullet API key | - |
| `CHECK_INTERVAL_MINUTES` | No | Minutes between checks | 5 |
| `NOTIFICATION_COOLDOWN_MINUTES` | No | Minutes between notifications | 30 |

## Running as Background Service 🔄

### Windows - PowerShell Background
```powershell
Start-Process python -ArgumentList "simple_monitor.py" -WindowStyle Hidden
```

### Windows - Task Scheduler
1. Open Task Scheduler
2. Create Basic Task
3. Set to run: `python C:\path\to\google-form-monitor\simple_monitor.py`
4. Set trigger (e.g., at startup)

## Project Structure 📁

```
google-form-monitor/
├── simple_monitor.py           # 🎯 Main monitoring script
├── google_forms_checker.py     # 🔍 Form status detection
├── pushbullet_notifications.py # 📱 Pushbullet notifications (direct API)
├── requirements.txt            # 📦 Dependencies
├── .env                       # 🔐 Your configuration
├── .env.example              # 📝 Configuration template
└── README.md                 # 📖 This file
```

## How It Works 🔍

1. **Every X minutes** (configurable), fetches your Google Form page
2. **Parses the HTML** to look for "no longer accepting responses" text
3. **Detects status changes** (OPEN ↔ CLOSED) compared to previous check
4. **Sends Pushbullet notification** instantly to your phone via direct REST API calls
5. **Prevents spam** with configurable cooldown between notifications
6. **Provides detailed error feedback** for API communication issues

## Troubleshooting 🛠️

### Common Issues

**"FORM_URL must be set in .env file"**
- Make sure you have a `.env` file with your form URL

**"PUSHBULLET_API_KEY must be set in .env file"**
- Get your API key from pushbullet.com settings
- Add it to your `.env` file

**"Failed to send Pushbullet notification"**
- Check your API key is correct
- Make sure Pushbullet app is installed on your phone
- Verify your internet connection is working

**"API Error: 401 - Unauthorized"**
- Your Pushbullet API key is invalid or expired
- Generate a new API key from pushbullet.com settings

### Testing

```bash
# Test just Pushbullet notifications
python pushbullet_notifications.py

# Test just form checking
python google_forms_checker.py

# Test everything together
python simple_monitor.py --test
```

## License 📄

This project is open source. Use it however you'd like!

---

**🎉 Simple. Fast. Reliable.**

Never miss when your Google Form opens or closes again! 📱✨
