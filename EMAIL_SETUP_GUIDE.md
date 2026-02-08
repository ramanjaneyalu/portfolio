# Email Setup Guide for Resume Website

## Overview

Your resume website now has full email functionality! When someone submits the contact form:
- ✅ You receive an email with their message
- ✅ They receive a confirmation email
- ✅ All messages are stored in the system

## Setup Instructions

### Option 1: Gmail (Recommended - Easiest)

#### Step 1: Enable 2-Factor Authentication on Gmail
1. Go to: https://myaccount.google.com/
2. Click "Security" in left menu
3. Enable "2-Step Verification" if not already enabled
4. Follow the prompts

#### Step 2: Create Gmail App Password
1. Go to: https://myaccount.google.com/apppasswords
2. Select "Mail" and "Windows Computer" (or your device)
3. Click "Generate"
4. Copy the 16-character password shown

#### Step 3: Set Environment Variables

**Windows (Command Prompt):**
```bash
setx EMAIL_USER ramanjaneyalu44@gmail.com
setx EMAIL_PASSWORD "your_16_char_password"
```

**Windows (PowerShell):**
```powershell
[Environment]::SetEnvironmentVariable("EMAIL_USER", "ramanjaneyalu44@gmail.com", "User")
[Environment]::SetEnvironmentVariable("EMAIL_PASSWORD", "your_16_char_password", "User")
```

Then **restart your terminal** for changes to take effect.

#### Step 4: Update app.py (Optional)
If environment variables don't work, edit app.py directly:

```python
app.config['MAIL_USERNAME'] = 'ramanjaneyalu44@gmail.com'
app.config['MAIL_PASSWORD'] = 'your_16_char_password'
app.config['MAIL_DEFAULT_SENDER'] = 'ramanjaneyalu44@gmail.com'
```

### Option 2: Other Email Services

#### SendGrid
1. Sign up at https://sendgrid.com/
2. Create API key
3. In app.py, replace SMTP settings:
```python
app.config['MAIL_SERVER'] = 'smtp.sendgrid.net'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'apikey'
app.config['MAIL_PASSWORD'] = 'SG.your_api_key'
```

#### Outlook/Office 365
```python
app.config['MAIL_SERVER'] = 'smtp.office365.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'your_outlook_email@outlook.com'
app.config['MAIL_PASSWORD'] = 'your_outlook_password'
```

## Testing the Email System

### Step 1: Start Flask Server
```bash
python app.py
```

### Step 2: Visit Website
Open http://localhost:5000

### Step 3: Fill Contact Form
- **Name**: Test Name
- **Email**: your_test_email@gmail.com
- **Subject**: Test Subject
- **Message**: This is a test message

### Step 4: Submit and Check Emails
1. Check your inbox (ramanjaneyalu44@gmail.com) for the contact message
2. Check the test email address for the confirmation email

## Troubleshooting

### Email Not Sending?

**Check 1: Environment Variables**
```bash
# In Command Prompt, verify variables are set
echo %EMAIL_USER%
echo %EMAIL_PASSWORD%
```

Should output your email and password. If blank, restart terminal.

**Check 2: Gmail App Password**
- Make sure you used the 16-character password from "App passwords"
- Not your regular Gmail password
- Not a generated password from Security settings

**Check 3: Gmail Less Secure Apps**
- If using regular password (not recommended):
- Go to https://myaccount.google.com/lesssecureapps
- Enable "Less secure app access"

**Check 4: Terminal Output**
Look for error messages when form is submitted:
```
Email Error: [error message here]
```

**Check 5: Firewall/Antivirus**
- Some firewalls block SMTP port 587
- Try disabling temporarily to test
- Or ask your IT to whitelist smtp.gmail.com:587

### Common Errors

**Error: "MAIL_USERNAME not set"**
- Solution: Set environment variables (see Step 3 above)

**Error: "Authentication failed"**
- Check you're using 16-char app password, not Gmail password
- Verify email address spelling

**Error: "Connection refused"**
- Firewall is blocking SMTP
- Try contacting your network admin

**Error: "SMTPAuthenticationError"**
- 2FA not enabled on Gmail
- App password not created correctly
- Wrong password copied

## Features Included

### For You (Resume Owner)
- ✅ Receive emails from visitors
- ✅ See visitor's email and name
- ✅ Reply directly to their email
- ✅ All messages also stored in system

### For Visitors
- ✅ Success message after submission
- ✅ Receive confirmation email
- ✅ Form validation (required fields, valid email)
- ✅ Clear error messages if anything goes wrong

## Email Templates

### Email Sent to You
```
New Contact Form Submission

From: [Visitor Name]
Email: [Visitor Email]
Subject: [Subject Line]

Message:
[Full Message]

---
This email was sent from your resume website contact form.
```

### Confirmation Email to Visitor
```
Hello [Visitor Name],

Thank you for reaching out! I have received your message and will get back to you soon.

Your Message:
Subject: [Subject Line]
Message: [Full Message]

Best regards,
Ramanjaneyalu Taluri
ramanjaneyalu44@gmail.com
+91 9740275325
```

## Security Notes

⚠️ **Never commit passwords to GitHub!**
Always use environment variables for sensitive data.

### Secure Setup Checklist
- ✅ Use 2FA on Gmail
- ✅ Use App Passwords (not regular password)
- ✅ Store credentials in environment variables
- ✅ Never put passwords in code
- ✅ Never push .env files to GitHub

## Testing Without Email Setup

If you want to test without setting up email:

The contact form will still work! You'll see:
```
Your message has been received. (Email sending temporarily unavailable, but your message was stored)
```

The message is stored in the `messages` list and won't fail - only email sending will be skipped.

## Deployment Considerations

When deploying to production (Heroku, Railway, etc.):

1. Set environment variables in the platform's config
2. Don't hardcode credentials
3. Use platform's environment variable settings

### Heroku Example
```bash
heroku config:set EMAIL_USER=ramanjaneyalu44@gmail.com
heroku config:set EMAIL_PASSWORD=your_16_char_password
```

### Railway Example
Use the dashboard to set environment variables

## Support

If emails still don't work:
1. Check terminal output for error messages
2. Verify Gmail 2FA is enabled
3. Check 16-character app password is correct
4. Try a test email from Gmail directly to confirm credentials work

Good luck! 🚀

