# ✅ VERCEL DEPLOYMENT CHECKLIST

## Pre-Deployment (✅ DONE)

- ✅ Flask app adapted for Vercel (`api/index.py`)
- ✅ Vercel configuration created (`vercel.json`)
- ✅ Deployment ignore file created (`.vercelignore`)
- ✅ Requirements updated with production dependencies
- ✅ Code committed to GitHub
- ✅ Repository is public
- ✅ Branch set to `main`

**Repository**: https://github.com/ramanjaneyalu/portfolio

---

## Deployment Steps (DO THESE NOW)

### ☐ STEP 1: Create Vercel Account
- [ ] Go to https://vercel.com
- [ ] Click "Sign Up"
- [ ] Select "Continue with GitHub"
- [ ] Authorize Vercel to access your GitHub
- [ ] Complete setup (takes 2 minutes)

### ☐ STEP 2: Import Repository
- [ ] After signing in, click "New Project"
- [ ] Click "Continue" on "Import Git Repository"
- [ ] Search for "portfolio" in the search box
- [ ] Select "ramanjaneyalu/portfolio"
- [ ] Click "Import"

### ☐ STEP 3: Configure Environment Variables
In the "Configure Project" section, add these variables:

| Variable Name | Value |
|---|---|
| `EMAIL_USER` | Your Gmail email (e.g., ramanjaneyalu44@gmail.com) |
| `EMAIL_PASSWORD` | Your Gmail App Password (see below) |

**📧 To Get Gmail App Password:**
1. Go to https://myaccount.google.com/apppasswords
2. Sign in with your Google account
3. Select "Mail" + "Windows Computer"
4. Click "Generate"
5. Google will show a 16-character password
6. Copy this password
7. Paste it as `EMAIL_PASSWORD` in Vercel
8. ⚠️ Note: You need 2-Factor Authentication enabled

- [ ] Entered `EMAIL_USER`
- [ ] Entered `EMAIL_PASSWORD`
- [ ] Clicked "Save"

### ☐ STEP 4: Deploy
- [ ] Click the "Deploy" button
- [ ] Watch the deployment logs
- [ ] Wait for build to complete (2-5 minutes)
- [ ] You'll see "Congratulations! Your project has been deployed"
- [ ] Copy your live URL

### ☐ STEP 5: Test Your Site
- [ ] Visit your Vercel-provided URL (e.g., `https://portfolio-ramanjaneyalu.vercel.app`)
- [ ] ✅ Home page loads
- [ ] ✅ CSS styling looks correct
- [ ] ✅ Images load properly
- [ ] ✅ All sections visible (resume, skills, experience, education)
- [ ] ✅ Contact form appears at bottom
- [ ] ✅ No 404 errors in browser console

### ☐ STEP 6: Test Contact Form
- [ ] Fill out the contact form with test data
- [ ] Click "Send Message"
- [ ] Check your Gmail inbox (ramanjaneyalu44@gmail.com)
- [ ] You should receive:
  - [ ] Email from the visitor with their message
  - [ ] Confirmation email verification

### ☐ STEP 7 (Optional): Custom Domain
- [ ] Go to Vercel dashboard → Your Project → Settings → Domains
- [ ] Click "Add"
- [ ] Enter your custom domain name
- [ ] Update DNS records (Vercel will provide instructions)
- [ ] Wait 24-48 hours for DNS propagation

---

## Troubleshooting

### ❌ Build Fails
**Solution:**
1. Click on the failed deployment in Vercel dashboard
2. Go to "View Logs" to see the error
3. Common fixes:
   - Missing dependencies? Update `requirements.txt`
   - Path issues? Check `api/index.py` template/static paths
4. Fix locally, commit, and push to GitHub
5. Vercel will auto-redeploy

### ❌ "Cannot GET /" Error
**Solution:**
1. Verify `vercel.json` exists in your repository root
2. Verify `api/index.py` exists in `api/` folder
3. Go to Vercel Settings → Git → "Clear Build Cache"
4. Trigger redeploy

### ❌ Contact Form Not Sending Emails
**Solution:**
1. Verify `EMAIL_USER` and `EMAIL_PASSWORD` set in Vercel dashboard
2. Check that Gmail App Password was created correctly
3. Ensure Gmail 2FA is enabled
4. Check Vercel deployment logs for error messages
5. Try submitting form again while watching logs

### ❌ Static Files (CSS/JS) Not Loading
**Solution:**
1. Open browser DevTools (F12) → Network tab
2. Look for 404 errors for static files
3. Verify `/static/` folder structure in git
4. Check paths in `templates/index.html` (should be `/static/...`)

### ❌ "Permission denied" or Auth Errors
**Solution:**
1. Double-check Gmail App Password (not your regular password)
2. Ensure 2FA is enabled on your Gmail account
3. Go to https://myaccount.google.com/apppasswords again
4. Create a new App Password if needed
5. Update in Vercel → Settings → Environment Variables

---

## After Deployment

### 🎉 Success! Your Site is Live
- Your portfolio is now live at: `https://your-vercel-url.vercel.app`
- Share the link with recruiters and connections
- It's automatically backed up and version controlled on GitHub

### 📝 Making Updates
When you want to update your portfolio:

1. Make changes locally:
   ```bash
   cd C:\Users\raman\OneDrive\Desktop\python\porfolio
   # Edit files as needed
   ```

2. Test locally:
   ```bash
   python app.py
   # Visit http://localhost:5000
   ```

3. Commit and push:
   ```bash
   git add .
   git commit -m "Update portfolio with new experience"
   git push
   ```

4. Vercel automatically redeploys your site (watch dashboard)

### 🔧 Useful Commands
```bash
# View local status
git status

# See recent changes
git log --oneline -n 5

# View remote repository
git remote -v

# Update files from local to live
git push origin main
```

---

## 📞 Need Help?

| Issue | Resource |
|-------|----------|
| Vercel deployment | https://vercel.com/docs/frameworks/flask |
| Python on Vercel | https://vercel.com/docs/concepts/functions/serverless-functions/runtimes/python |
| Environment variables | https://vercel.com/docs/concepts/projects/environment-variables |
| Gmail App Passwords | https://support.google.com/accounts/answer/185833 |
| GitHub Push Issues | https://docs.github.com/en/get-started/using-git/pushing-commits-to-a-remote-repository |

---

## 📊 Deployment Statistics

- **Deploy Time**: 3-5 minutes
- **Build Time**: 2-3 minutes
- **Free Tier Limit**: 100 function invocations/day
- **Uptime**: 99.95%
- **Automatic HTTPS**: Yes
- **Auto-redeploy on push**: Yes
- **Cost**: Free for portfolio

---

## 🎯 Quick Links

- **Your Repository**: https://github.com/ramanjaneyalu/portfolio
- **Vercel Dashboard**: https://vercel.com/dashboard
- **Gmail Settings**: https://myaccount.google.com
- **Your Deployed Site**: https://portfolio-yourdomain.vercel.app (after deploy)

---

**You're ready to deploy! Follow the steps above and your portfolio will be live in minutes! 🚀**

Good luck! 💪


