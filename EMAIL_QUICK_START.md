# ⚡ Quick Email Setup (5 Minutes)

## What You Need to Do

### Step 1: Enable Gmail 2FA (2 minutes)
1. Go to: https://myaccount.google.com/
2. Click "Security" → "2-Step Verification"
3. Follow prompts to enable it

### Step 2: Create Gmail App Password (2 minutes)
1. Go to: https://myaccount.google.com/apppasswords
2. Select: "Mail" and "Windows Computer"
3. Click "Generate"
4. **Copy the 16-character password** (looks like: xxxx xxxx xxxx xxxx)

### Step 3: Set Environment Variables (1 minute)

**Open Command Prompt** and run:

```bash
setx EMAIL_USER ramanjaneyalu44@gmail.com
setx EMAIL_PASSWORD "paste_your_16_char_password_here"
```

Replace `paste_your_16_char_password_here` with the actual password from Step 2.

**Example:**
```bash
setx EMAIL_USER ramanjaneyalu44@gmail.com
setx EMAIL_PASSWORD "abcd efgh ijkl mnop"
```

### Step 4: Restart Terminal & Test

1. **Close** current Command Prompt
2. **Open new** Command Prompt
3. **Run** your Flask app:
   ```bash
   cd C:\Users\raman\OneDrive\Desktop\python
   python app.py
   ```
4. **Visit** http://localhost:5000
5. **Test** the contact form - you should receive emails!

---

## Troubleshooting

### Emails Not Sending?

**Check 1:** Did you copy the full 16-character password?
- Should look like: `abcd efgh ijkl mnop` (with spaces)
- NOT your regular Gmail password

**Check 2:** Did you restart the terminal after setting variables?
- Close terminal completely
- Open new terminal
- Try again

**Check 3:** Is 2FA enabled on Gmail?
- Go to https://myaccount.google.com/security
- Make sure "2-Step Verification" is ON

---

## What Happens When Form is Submitted

✅ **You receive an email** at ramanjaneyalu44@gmail.com with:
- Visitor's name and email
- Subject and message
- Ability to reply directly

✅ **Visitor receives confirmation email** saying you got their message

✅ **Messages are also stored** in the system as backup

---

## Need Help?

Read the full guide: `EMAIL_SETUP_GUIDE.md` in your project folder

Common issues and solutions included there!

---

**That's it!** 🎉 Your email system is ready to use!

