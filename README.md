# Professional Resume Website

A modern, responsive Flask-based resume website showcasing your professional skills, experience, education, and contact information.

## Features

✨ **Modern Design**
- Clean, professional UI with smooth animations
- Fully responsive (mobile, tablet, desktop)
- Beautiful gradient hero section
- Dark theme with accent colors

📱 **Responsive Layout**
- Mobile-first design approach
- Works perfectly on all screen sizes
- Touch-friendly navigation

🎯 **Key Sections**
- **Hero Section**: Eye-catching introduction with call-to-action buttons
- **About Me**: Personal introduction with contact details
- **Skills**: Visual skill cards with gradient background
- **Experience**: Timeline view of professional experience
- **Education**: Qualifications and achievements
- **Contact Form**: Functional contact form for inquiries

🚀 **Interactive Features**
- Smooth scrolling navigation
- Mobile hamburger menu
- Animated elements on scroll
- Form validation
- Contact form submission handling

## Project Structure

```
python/
├── app.py                    # Flask application
├── requirements.txt          # Python dependencies
├── templates/
│   └── index.html           # Main HTML template
├── static/
│   ├── style.css            # Stylesheet
│   └── script.js            # JavaScript functionality
└── README.md                # This file
```

## Installation

### 1. Clone or Download the Project

```bash
cd python
```

### 2. Create a Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## Usage

### 1. Run the Flask Application

```bash
python app.py
```

You should see output like:
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://localhost:5000
```

### 2. Open in Your Browser

Visit: **http://localhost:5000**

### 3. Customize Your Information

Edit `app.py` and update the `resume_data` dictionary with your information:

```python
resume_data = {
    'name': 'Your Name',
    'title': 'Your Title',
    'email': 'your.email@example.com',
    'phone': '+1 (XXX) XXX-XXXX',
    'location': 'Your Location',
    'about': 'Your bio...',
    'skills': [...],
    'experience': [...],
    'education': [...],
    'social_links': {...}
}
```

## Customization Guide

### Update Personal Information

Edit `app.py` and modify the `resume_data` dictionary:

**Skills**
```python
'skills': [
    'Python', 'Flask', 'JavaScript', 'React', 'SQL', 'Git'
]
```

**Experience**
```python
'experience': [
    {
        'position': 'Job Title',
        'company': 'Company Name',
        'duration': '2023 - Present',
        'description': 'Description of your work...'
    }
]
```

**Education**
```python
'education': [
    {
        'degree': 'Degree Name',
        'school': 'University Name',
        'field': 'Field of Study',
        'year': '2022',
        'achievements': ['Achievement 1', 'Achievement 2']
    }
]
```

**Social Links**
```python
'social_links': {
    'github': 'https://github.com/yourusername',
    'linkedin': 'https://linkedin.com/in/yourusername',
    'twitter': 'https://twitter.com/yourusername'
}
```

### Change Colors

Edit `static/style.css` and modify the CSS variables:

```css
:root {
    --primary-color: #2563eb;      /* Main color */
    --secondary-color: #1e40af;    /* Hover color */
    --text-color: #1f2937;         /* Text color */
    --light-text: #6b7280;         /* Light text */
    --bg-color: #f9fafb;           /* Background */
}
```

### Modify Hero Gradient

Edit the hero section in `static/style.css`:

```css
.hero {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}
```

## Contact Form

The contact form is fully functional and includes:
- Form validation
- Error handling
- Success/error messages
- Email validation

### Sending Emails (Optional)

To enable actual email sending, update the `/contact` route in `app.py`:

```python
import smtplib
from email.mime.text import MIMEText

# Add email sending logic
sender_email = "your_email@gmail.com"
sender_password = "your_app_password"

msg = MIMEText(message)
msg['Subject'] = f"New Resume Inquiry: {subject}"
msg['From'] = email
msg['To'] = resume_data['email']

with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
    server.login(sender_email, sender_password)
    server.sendmail(email, resume_data['email'], msg.as_string())
```

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## Performance

- Fast loading times
- Optimized animations
- Responsive images
- Clean, minimal code

## Deployment

### Deploy to Heroku

1. Create `Procfile`:
```
web: python app.py
```

2. Create `.gitignore`:
```
venv/
__pycache__/
*.pyc
.env
```

3. Deploy:
```bash
heroku create your-app-name
git push heroku main
```

### Deploy to PythonAnywhere

1. Upload files to PythonAnywhere
2. Configure web app with Flask
3. Set up Python 3.x environment
4. Done!

### Deploy to Vercel/Netlify

For static hosting, export as HTML:
1. Generate static HTML from Flask
2. Upload to Vercel/Netlify
3. Configure environment variables

## Troubleshooting

### Port Already in Use
```bash
# Change port in app.py
app.run(debug=True, host='localhost', port=5001)
```

### Module Not Found
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

### CSS/JS Not Loading
- Clear browser cache (Ctrl+Shift+Delete)
- Check browser console for 404 errors
- Verify file paths in templates

## Future Enhancements

- [ ] Blog section
- [ ] Project portfolio
- [ ] Testimonials section
- [ ] Dark mode toggle
- [ ] Multi-language support
- [ ] Email notifications
- [ ] Analytics integration
- [ ] Search functionality

## License

This project is open source and available under the MIT License.

## Support

For issues or questions, feel free to reach out!

---

**Made with ❤️ using Flask**

