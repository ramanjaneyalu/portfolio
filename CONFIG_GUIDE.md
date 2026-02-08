# Configuration Guide

## Complete Setup Instructions

This guide will help you fully customize your Flask resume website.

## 1. Basic Information

### File: `app.py`

Find this section and update it:

```python
resume_data = {
    'name': 'Ramanjaneyalu',  # Your full name
    'title': 'Full Stack Developer',  # Your job title
    'email': 'your.email@example.com',  # Your email
    'phone': '+1 (XXX) XXX-XXXX',  # Your phone number
    'location': 'Your Location',  # City, State or Country
    'about': 'Passionate Full Stack Developer...',  # Your bio (2-3 sentences)
    
    # ... rest of config
}
```

## 2. Skills Configuration

Update the skills list in `app.py`:

```python
'skills': [
    'Python',
    'Flask',
    'Django',
    'JavaScript',
    'React',
    'HTML/CSS',
    'SQL',
    'PostgreSQL',
    'MongoDB',
    'Git',
    'Docker',
    'REST APIs',
    'Bootstrap',
    'Tailwind CSS'
]
```

Add or remove skills as needed. They will appear as cards with a gradient background.

## 3. Work Experience Configuration

Add your job experiences:

```python
'experience': [
    {
        'position': 'Full Stack Developer',  # Your job title
        'company': 'Company Name',  # Company name
        'duration': '2023 - Present',  # Dates worked
        'description': 'A brief description of your responsibilities and achievements.'
    },
    {
        'position': 'Junior Developer',
        'company': 'Previous Company',
        'duration': '2022 - 2023',
        'description': 'Another description...'
    }
]
```

**Tips:**
- List experiences in reverse chronological order (newest first)
- Keep descriptions concise (1-2 sentences)
- Include key achievements
- Add action verbs (Built, Developed, Implemented, etc.)

## 4. Education Configuration

Add your education:

```python
'education': [
    {
        'degree': 'Bachelor of Science in Computer Science',
        'school': 'Your University Name',
        'field': 'Computer Science',
        'year': '2022',
        'achievements': [
            'GPA: 3.8/4.0',
            'Dean\'s List',
            'Completed capstone project on web applications'
        ]
    },
    {
        'degree': 'Relevant Certifications',
        'school': 'Online Platforms',
        'field': 'Web Development & Python',
        'year': '2021-2023',
        'achievements': [
            'Full Stack Web Development Certification',
            'Python Programming Certificate',
            'Responsive Web Design Certificate'
        ]
    }
]
```

## 5. Social Media Links

Update your social profiles:

```python
'social_links': {
    'github': 'https://github.com/yourusername',
    'linkedin': 'https://linkedin.com/in/yourusername',
    'twitter': 'https://twitter.com/yourusername'
}
```

Leave a URL empty to hide that link from the site.

## 6. Design Customization

### Change Colors

Edit `static/style.css`:

```css
:root {
    --primary-color: #2563eb;      /* Main blue color */
    --secondary-color: #1e40af;    /* Darker blue for hover */
    --text-color: #1f2937;         /* Dark text */
    --light-text: #6b7280;         /* Gray text */
    --bg-color: #f9fafb;           /* Light background */
    --white: #ffffff;              /* White */
    --border-color: #e5e7eb;       /* Light border */
}
```

**Popular Color Combinations:**

**Professional Blue**
```css
--primary-color: #2563eb;
--secondary-color: #1e40af;
```

**Modern Purple**
```css
--primary-color: #7c3aed;
--secondary-color: #6d28d9;
```

**Vibrant Teal**
```css
--primary-color: #14b8a6;
--secondary-color: #0d9488;
```

**Bold Orange**
```css
--primary-color: #f97316;
--secondary-color: #ea580c;
```

**Corporate Gray**
```css
--primary-color: #475569;
--secondary-color: #334155;
```

### Change Hero Gradient

Find the `.hero` class in `static/style.css`:

```css
.hero {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}
```

**Popular Gradients:**

```css
/* Sunset */
background: linear-gradient(135deg, #f97316 0%, #ec4899 100%);

/* Ocean */
background: linear-gradient(135deg, #0ea5e9 0%, #06b6d4 100%);

/* Forest */
background: linear-gradient(135deg, #10b981 0%, #14b8a6 100%);

/* Night */
background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);

/* Fire */
background: linear-gradient(135deg, #f87171 0%, #dc2626 100%);
```

### Change Font

In `static/style.css`, find the `body` rule:

```css
body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
}
```

Replace with your font:

```css
/* Modern */
font-family: 'Inter', 'Helvetica Neue', sans-serif;

/* Elegant */
font-family: 'Georgia', serif;

/* Playful */
font-family: 'Comic Sans MS', 'Trebuchet MS', sans-serif;
```

## 7. Contact Form Customization

The contact form is in `templates/index.html`.

To add email sending capability, update the `/contact` route in `app.py`:

```python
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

@app.route('/contact', methods=['POST'])
def contact():
    data = request.json
    
    # Send email
    sender_email = "your_email@gmail.com"
    sender_password = "your_app_password"  # Use Gmail App Password
    recipient_email = resume_data['email']
    
    try:
        server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
        server.login(sender_email, sender_password)
        
        # Create message
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = recipient_email
        msg['Subject'] = f"New Resume Inquiry: {data['subject']}"
        
        body = f"""
        New message from {data['name']} ({data['email']})
        
        Subject: {data['subject']}
        
        Message:
        {data['message']}
        """
        
        msg.attach(MIMEText(body, 'plain'))
        server.send_message(msg)
        server.quit()
        
        return jsonify({'success': True, 'message': 'Message sent successfully!'})
    except Exception as e:
        return jsonify({'success': False, 'message': 'Failed to send email'}), 500
```

**Setup Gmail:**
1. Go to myaccount.google.com
2. Security → App passwords
3. Generate password for Mail
4. Use that password in the code

## 8. Section Visibility

To hide a section, comment it out in `templates/index.html`:

```html
<!-- Hide Skills Section
<section id="skills" class="section skills-section">
    ...
</section>
-->
```

Or remove the navigation link in the navbar:
```html
<!-- <a href="#skills" class="nav-link">Skills</a> -->
```

## 9. Responsive Design Testing

Test on different devices:

**Desktop**: Full size browser
**Tablet**: F12 → Ctrl+Shift+M → Choose iPad
**Mobile**: F12 → Ctrl+Shift+M → Choose iPhone

All sections should adapt automatically.

## 10. Performance Tips

1. **Compress Images**: Use TinyPNG before adding to site
2. **Lazy Loading**: Large images load only when visible
3. **Minify CSS/JS**: Remove unnecessary characters
4. **Browser Caching**: Files load faster on repeat visits

## 11. SEO Optimization

Update in `templates/index.html`:

```html
<title>Your Name - Full Stack Developer | Resume</title>
<meta name="description" content="Professional resume of Your Name, a full stack developer...">
<meta name="keywords" content="developer, python, flask, web development">
```

## 12. Creating Additional Pages

To add a new section, edit `templates/index.html`:

```html
<section id="portfolio" class="section">
    <div class="container">
        <h2 class="section-title">My Projects</h2>
        <!-- Add your content -->
    </div>
</section>
```

Add corresponding style in `static/style.css`:

```css
.portfolio-section {
    background: var(--white);
}
```

Add link in navbar:

```html
<a href="#portfolio" class="nav-link">Portfolio</a>
```

## Testing Checklist

- [ ] All text is correct and spell-checked
- [ ] Links work (social media, contact)
- [ ] Form submission works
- [ ] Mobile responsive (test on phone)
- [ ] Images load properly
- [ ] Colors look good
- [ ] Font is readable
- [ ] No broken animations
- [ ] Navigation menu works

## Common Issues & Solutions

### Text Not Updating
- Save file (Ctrl + S)
- Restart Flask server (Ctrl + C, then `python app.py`)
- Hard refresh browser (Ctrl + Shift + R)

### Image Not Showing
- Image file must be in `static` folder
- Use correct file path: `{{ url_for('static', filename='image.jpg') }}`

### Contact Form Not Working
- Check browser console (F12)
- Ensure Flask server is running
- Check network tab for errors

### Styling Not Applied
- Verify CSS file is saved
- Check file path in HTML
- Clear browser cache

---

For more help, see `README.md` and `QUICK_START.md`

