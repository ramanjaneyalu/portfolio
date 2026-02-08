# Vercel Deployment Guide for Portfolio Flask App

## Changes Made for Vercel Compatibility

I've made the following changes to make your Flask app compatible with Vercel's serverless platform:

### 1. **Created `api/index.py`** 
   - Moved your Flask app to the `api/` directory (Vercel requirement for Python)
   - Updated template and static folder paths to work with Vercel's directory structure
   - Exported the app as `handler` for Vercel to recognize it

### 2. **Created `vercel.json`**
   - Configuration file that tells Vercel how to build and run your app
   - Specifies the Python build target and routes
   - Includes environment variable placeholders for EMAIL_USER and EMAIL_PASSWORD

### 3. **Updated `requirements.txt`**
   - Added `python-dotenv==1.0.0` for environment variable management
   - Added `gunicorn==21.2.0` (production WSGI server)

### 4. **Created `.vercelignore`**
   - Tells Vercel which files/folders to ignore during deployment
   - Excludes virtual environments, cache, and documentation files

### 5. **Original `app.py` remains unchanged**
   - Keep this file; it's still used locally for development

---

## Step-by-Step Deployment Instructions

### **STEP 1: Prepare Your Repository**

1. Commit all changes to git:
   ```bash
   cd "C:\Users\raman\OneDrive\Desktop\python\porfolio"
   git add .
   git commit -m "Add Vercel deployment configuration"
   git push -u origin main
   ```

2. Verify your repository is on GitHub (public):
   - Visit: https://github.com/ramanjaneyalu/portfolio
   - Confirm all files are there (especially `api/index.py`, `vercel.json`, `requirements.txt`)

---

### **STEP 2: Create a Vercel Account**

1. Go to: https://vercel.com
2. Click **"Sign Up"** (top right)
3. Choose **"Continue with GitHub"**
4. Authorize Vercel to access your GitHub account
5. Complete the setup wizard

---

### **STEP 3: Import Your Repository to Vercel**

1. After signing in to Vercel, you'll see a dashboard
2. Click **"New Project"** (or **"Add New..."** → **"Project"**)
3. Under **"Import Git Repository"**, click **"Continue"**
4. Search for **"portfolio"** in the repository list
5. Select **"ramanjaneyalu/portfolio"**
6. Click **"Import"**

---

### **STEP 4: Configure Environment Variables**

1. After importing, you'll see the **"Configure Project"** screen
2. Scroll down to **"Environment Variables"**
3. Add the following variables:

   | Name | Value |
   |------|-------|
   | `EMAIL_USER` | Your Gmail email (e.g., `ramanjaneyalu44@gmail.com`) |
   | `EMAIL_PASSWORD` | Your Gmail App Password (see below) |

4. **How to get Gmail App Password:**
   - Go to: https://myaccount.google.com/apppasswords
   - Select **"Mail"** and **"Windows Computer"**
   - Google will generate a 16-character password
   - Copy and paste it as `EMAIL_PASSWORD`
   - ⚠️ **Note:** This requires 2-Factor Authentication enabled on your Gmail account

5. Click **"Save"** after adding both variables

---

### **STEP 5: Deploy**

1. Vercel will automatically detect `vercel.json` and build settings
2. Click **"Deploy"** button
3. Wait for the build to complete (2-5 minutes)
4. Once successful, you'll see a live URL like:
   - `https://portfolio-ramanjaneyalu.vercel.app` (or similar)

---

### **STEP 6: Verify Deployment**

1. Visit your deployed URL (shown on the dashboard)
2. Test the following:
   - ✅ Home page loads with your resume
   - ✅ All styling (CSS) appears correct
   - ✅ All images load properly
   - ✅ JavaScript functionality works (if any)
   - ✅ Contact form submission works

---

### **STEP 7: Custom Domain (Optional)**

To use a custom domain instead of `vercel.app`:

1. Go to your Vercel project **"Settings"** → **"Domains"**
2. Click **"Add"** and enter your domain name
3. Follow Vercel's DNS configuration instructions
4. (You can buy a domain from GoDaddy, Namecheap, or any registrar)

---

## Important Notes

### **Email Configuration**
- Your contact form will send emails via Gmail SMTP
- Emails are sent to: `ramanjaneyalu44@gmail.com` (configured in `app.py`)
- Confirmation emails are sent back to the visitor
- If email fails, the message is still stored, and a success response is returned

### **Environment Variables in Production**
- Never commit `.env` files to git (already in `.gitignore`)
- Always set variables in Vercel dashboard
- For local development, create a `.env` file:
  ```
  EMAIL_USER=your_email@gmail.com
  EMAIL_PASSWORD=your_app_password
  ```

### **Vercel Limitations**
- **No persistent storage**: Messages stored in `messages = []` list will be lost when the app restarts (good for demo, not production)
- **Execution time limit**: 30 seconds per request (should be fine for your app)
- **Free tier limits**: 100 function invocations per day (more than enough for a portfolio)

### **Production Recommendations** (Future)
- Replace in-memory `messages = []` with a database (e.g., Firebase, MongoDB)
- Add authentication to `/messages` endpoint
- Implement rate limiting for contact form

---

## Troubleshooting

### **Deployment Fails at Build**
1. Check Vercel logs: Go to **"Deployments"** tab → Click failed deployment → **"View Logs"**
2. Common errors:
   - Missing dependencies: Make sure all are in `requirements.txt`
   - Python version: Vercel uses Python 3.11+ by default (compatible with your code)
   - Template/static path issues: Already fixed in `api/index.py`

### **404 or "Cannot GET /" Error**
- Verify `api/index.py` exists and has correct path
- Check `vercel.json` is in root directory
- Clear Vercel cache: Go to **"Settings"** → **"Git"** → **"Clear Build Cache"** and redeploy

### **Contact Form Not Sending Emails**
1. Verify `EMAIL_USER` and `EMAIL_PASSWORD` are set in Vercel dashboard
2. Check that Gmail 2FA is enabled and App Password is created correctly
3. Go to **"Deployments"** and check the **"Logs"** for error messages
4. Try submitting form again and watch logs in real-time

### **Static Files (CSS/JS/Images) Not Loading**
1. Check browser DevTools → Network tab for 404 errors
2. Verify `static/` folder structure is intact in git
3. Check paths in templates: should be `/static/...`

---

## Quick Redeploy After Changes

When you make changes locally:

1. Test locally:
   ```bash
   cd "C:\Users\raman\OneDrive\Desktop\python\porfolio"
   python app.py
   ```

2. Commit and push:
   ```bash
   git add .
   git commit -m "Your commit message"
   git push
   ```

3. Vercel will automatically redeploy on push (if auto-deploy is enabled)
4. Check deployment status in Vercel dashboard

---

## File Structure After Changes

```
portfolio/
├── api/
│   └── index.py              ← Main Flask app (Vercel entry point)
├── static/
│   ├── style.css
│   ├── script.js
│   └── img/
├── templates/
│   └── index.html
├── app.py                     ← Keep for local development
├── requirements.txt           ← Updated with prod dependencies
├── vercel.json               ← Vercel configuration (NEW)
├── .vercelignore             ← Vercel ignore file (NEW)
├── .gitignore
└── [other documentation files]
```

---

## Support & Next Steps

- **Vercel Docs**: https://vercel.com/docs/frameworks/flask
- **Python on Vercel**: https://vercel.com/docs/concepts/functions/serverless-functions/runtimes/python
- **Environment Variables**: https://vercel.com/docs/concepts/projects/environment-variables

Good luck! Your portfolio will be live in minutes! 🚀


