# Quick Start Guide

## Your Flask Resume Website is Ready! 🎉

### What Was Created

I've built a complete, professional Flask resume website with:

✅ **Modern Design** - Clean, responsive UI with animations
✅ **Fully Responsive** - Works on desktop, tablet, and mobile
✅ **Interactive Form** - Contact form with validation
✅ **Professional Layout** - Hero section, skills, experience, education
✅ **Easy to Customize** - Simple data structure for your information

### Project Files

```
python/
├── app.py                    # Flask backend - UPDATE YOUR INFO HERE
├── requirements.txt          # Python dependencies
├── README.md                 # Full documentation
├── templates/
│   └── index.html           # HTML structure
├── static/
│   ├── style.css            # Styling (Beautiful gradient design)
│   └── script.js            # Interactivity
```

## How to Run

### Option 1: Using PyCharm (Recommended)

1. Open PyCharm
2. Open the project folder: `C:\Users\raman\OneDrive\Desktop\python`
3. Right-click on `app.py`
4. Select "Run 'app'"
5. Open browser: `http://localhost:5000`

### Option 2: Using Command Line

```bash
cd C:\Users\raman\OneDrive\Desktop\python
python app.py
```

Then visit: `http://localhost:5000`

## Customization Steps

### Step 1: Update Your Information in `app.py`

Open `app.py` and find the `resume_data` dictionary. Update these sections:

```python
resume_data = {
    'name': 'YOUR NAME HERE',  # ← Change this
    'title': 'YOUR JOB TITLE HERE',  # ← Change this
    'email': 'your.email@example.com',  # ← Change this
    'phone': '+1 (XXX) XXX-XXXX',  # ← Change this
    'location': 'Your City, State',  # ← Change this
    'about': 'Your bio here...',  # ← Change this
    
    'skills': [
        'Python', 'Flask', 'JavaScript',  # ← Update with your skills
        # Add more skills...
    ],
    
    'experience': [
        {
            'position': 'Your Job Title',  # ← Update
            'company': 'Company Name',  # ← Update
            'duration': '2023 - Present',  # ← Update
            'description': 'What you did...'  # ← Update
        }
    ],
    
    'education': [
        {
            'degree': 'Your Degree',  # ← Update
            'school': 'Your University',  # ← Update
            'field': 'Your Field',  # ← Update
            'year': '2022',  # ← Update
            'achievements': [  # ← Update
                'Achievement 1',
                'Achievement 2'
            ]
        }
    ],
    
    'social_links': {
        'github': 'https://github.com/yourusername',  # ← Update
        'linkedin': 'https://linkedin.com/in/yourusername',  # ← Update
        'twitter': 'https://twitter.com/yourusername'  # ← Update
    }
}
```

### Step 2: Customize Colors (Optional)

Edit `static/style.css` and change these colors:

```css
:root {
    --primary-color: #2563eb;      /* Change to your color */
    --secondary-color: #1e40af;    /* Change to your color */
}
```

### Step 3: Change Hero Gradient (Optional)

In `static/style.css`, find `.hero` section:

```css
.hero {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    /* ↑ Change these color codes */
}
```

Popular gradient colors:
- Purple → Pink: `#667eea 0%, #764ba2 100%`
- Blue → Purple: `#0066ff 0%, #7c3aed 100%`
- Teal → Blue: `#14b8a6 0%, #3b82f6 100%`
- Orange → Red: `#f97316 0%, #ef4444 100%`

## Features Overview

### 🏠 Hero Section
- Eye-catching introduction
- Call-to-action buttons
- Social media links
- Smooth animations

### 📋 About Section
- Personal introduction
- Contact information
- Professional summary

### 🛠️ Skills Section
- Visual skill cards
- Colorful gradient background
- Hover animations

### 💼 Experience Section
- Timeline view
- Job descriptions
- Dates and positions
- Company names

### 🎓 Education Section
- Degree information
- Achievements list
- University details
- Year graduated

### 📧 Contact Form
- Name, email, subject, message fields
- Form validation
- Success/error messages
- Auto-clear after submission

## Troubleshooting

### Port Already in Use

If port 5000 is already in use, change it in `app.py`:

```python
if __name__ == '__main__':
    app.run(debug=True, host='localhost', port=5001)  # ← Change 5000 to 5001
```

### CSS/JS Not Loading

1. Clear browser cache: `Ctrl + Shift + Delete`
2. Hard refresh: `Ctrl + Shift + R`
3. Check that `static` folder exists with files inside

### Changes Not Showing

1. Save the file (Ctrl + S)
2. Stop the Flask server (Press Ctrl + C in terminal)
3. Start again: `python app.py`
4. Refresh browser: `Ctrl + R` or `F5`

## Next Steps

Once your site is running and customized:

1. **Test the contact form** - Check that messages work
2. **Mobile test** - View on phone/tablet (use Ctrl + Shift + I in browser)
3. **Social links** - Verify they link to your profiles
4. **Colors** - Make sure everything looks good

## Deployment (Later)

When you're ready to share your site online:

- **Free Option 1**: Deploy to Render.com (free tier)
- **Free Option 2**: Deploy to Railway.app
- **Free Option 3**: Deploy to PythonAnywhere
- **Paid Option**: Deploy to Heroku

See `README.md` for deployment instructions.

## Support

For help:
1. Check `README.md` for detailed documentation
2. Review the comments in `app.py`
3. Check browser console for JavaScript errors (F12)

---

**Your resume website is ready to go! 🚀**

Just customize your information and run `python app.py`

Visit: http://localhost:5000

