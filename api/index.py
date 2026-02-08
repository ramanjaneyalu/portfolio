from flask import Flask, render_template, request, jsonify
from datetime import datetime
from flask_mail import Mail, Message
import os

app = Flask(__name__, template_folder='../templates', static_folder='../static')
app.config['SECRET_KEY'] = 'your_secret_key_here'

# Email Configuration
# IMPORTANT: Update these with your Gmail credentials
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.environ.get('EMAIL_USER', 'your_email@gmail.com')
app.config['MAIL_PASSWORD'] = os.environ.get('EMAIL_PASSWORD', 'your_app_password')
app.config['MAIL_DEFAULT_SENDER'] = os.environ.get('EMAIL_USER', 'your_email@gmail.com')

mail = Mail(app)

# Resume data - Update this with your actual information
resume_data = {
    'name': 'Ramanjaneyalu Taluri',
    'title': 'Backend Developer',
    'email': 'ramanjaneyalu44@gmail.com',
    'phone': '+91 9740275325',
    'location': 'Bellandur, Karnataka, India',
    'about': 'Motivated and detail-oriented backend developer with over 8+ years of hands-on experience in Python-based web development, specializing in frameworks such as Django, Flask, and Eve. Proven ability to design, build, and maintain scalable backend services and RESTful APIs.',
    'skills': [
        {'name': 'Python', 'icon': 'fab fa-python'},
        {'name': 'Django', 'icon': 'devicon-django-plain'},
        {'name': 'Flask', 'icon': 'fas fa-server'},
        {'name': 'FastAPI', 'icon': 'fas fa-bolt'},
        {'name': 'Eve', 'icon': 'fas fa-atom'},
        {'name': 'Pyspark', 'icon': 'fas fa-fire'},
        {'name': 'Airflow', 'icon': 'fas fa-wind'},
        {'name': 'NumPy', 'icon': 'devicon-numpy-plain'},
        {'name': 'Pandas', 'icon': 'fas fa-table'},
        {'name': 'MongoDB', 'icon': 'devicon-mongodb-plain'},
        {'name': 'MySQL', 'icon': 'devicon-mysql-plain'},
        {'name': 'PostgreSQL', 'icon': 'devicon-postgresql-plain'},
        {'name': 'Redis', 'icon': 'devicon-redis-plain'},
        {'name': 'HTML', 'icon': 'fab fa-html5'},
        {'name': 'CSS', 'icon': 'fab fa-css3-alt'},
        {'name': 'Bootstrap', 'icon': 'fab fa-bootstrap'},
        {'name': 'JavaScript', 'icon': 'fab fa-js'},
        {'name': 'jQuery', 'icon': 'devicon-jquery-plain'},
        {'name': 'GIT', 'icon': 'fab fa-git-alt'},
        {'name': 'Kafka', 'icon': 'fas fa-stream'},
        {'name': 'Tensorflow', 'icon': 'devicon-tensorflow-original'},
        {'name': 'Scikit-learn', 'icon': 'fas fa-brain'},
        {'name': 'PyPDF2', 'icon': 'fas fa-file-pdf'},
        {'name': 'Protobuf', 'icon': 'fas fa-cubes'},
        {'name': 'Dash', 'icon': 'fas fa-chart-line'}
    ],
    'experience': [
        {
            'position': 'AVP — Python Developer',
            'company': 'HSBC, Bangalore',
            'duration': 'Dec 2023 - Present',
            'description': 'Equity Quants Team lead developing scalable backend services. Designed and implemented REST APIs (Cega, Robustification, EQ-Quant-Data). Built comprehensive pytest regression test suites, Grafana dashboards, and automated cron jobs. Developed interactive tools using Dash AG Grid for seamless data manipulation and storage.'
        },
        {
            'position': 'Product Engineer',
            'company': 'Embibe Technologies, Bangalore',
            'duration': 'Nov 2021 - Dec 2023',
            'description': 'Content Generation team member building backend APIs and microservices. Migrated Ruby on Rails code to Python REST APIs, implemented Kafka-based data processing, and created Azure blob storage solutions. Developed PDF processing utilities, async task management with Celery, and automated data migration scripts.'
        },
        {
            'position': 'Software Engineer',
            'company': 'PowerUp Cloud (L&T), Bangalore',
            'duration': 'Feb 2020 - Nov 2021',
            'description': 'Eros Now CMS backend development. Built ads module, listing pages with advanced filtering and pagination, and partner management systems. Implemented Celery-based automated feed generation, Redis cache management, image variant processing, and comprehensive audit logging.'
        },
        {
            'position': 'Software Engineer',
            'company': 'Mphasis pvt.ltd, Bangalore',
            'duration': 'Jan 2018 - Jan 2020',
            'description': 'Charles Schwab project team. Developed Python Selenium automation framework reducing manual testing by 90%. Built and deployed Flask applications, created React dashboards for test result visualization, and implemented machine learning solutions using TensorFlow.'
        }
    ],
    'education': [
        {
            'degree': 'Bachelor of Engineering (B.E)',
            'school': 'SDM College of Engineering and Technology, Dharwad',
            'field': 'Engineering',
            'year': '2013 - 2017',
            'achievements': [
                'CGPA: 8.6/10',
                '8+ years of professional experience',
                'Expertise in scalable backend architecture'
            ]
        }
    ],
    'interests': [
        'Apart from being a developer, I enjoy most of my time playing games.',
        'I follow a number of sci-fi and fantasy genre movies and television shows.',
        'I enjoy spending time keeping myself up to date on advancements in the development world.',
        'Love reading manga and watching anime (Death Note, Kingdom, One Piece).',
        'Reading books.',
        'Watching news covering current affairs and international relations.'
    ],
    'social_links': {
        'github': 'https://github.com/ramanjaneyalu',
        'linkedin': 'https://linkedin.com/in/ramanjaneyalu',
        'twitter': 'https://twitter.com/ramanjaneyalu'
    }
}

# Messages storage (in production, use a database)
messages = []

@app.route('/')
def home():
    return render_template('index.html', data=resume_data)

@app.route('/api/resume')
def get_resume():
    return jsonify(resume_data)

@app.route('/contact', methods=['POST'])
def contact():
    try:
        data = request.json
        name = data.get('name', '').strip()
        email = data.get('email', '').strip()
        subject = data.get('subject', '').strip()
        message = data.get('message', '').strip()

        # Validate input
        if not all([name, email, subject, message]):
            return jsonify({
                'success': False,
                'message': 'All fields are required'
            }), 400

        # Basic email validation
        if '@' not in email or '.' not in email:
            return jsonify({
                'success': False,
                'message': 'Please enter a valid email address'
            }, 400)

        # Store message
        messages.append({
            'name': name,
            'email': email,
            'subject': subject,
            'message': message,
            'timestamp': datetime.now().isoformat()
        })

        # Try to send email
        try:
            # Email to you (the resume owner)
            recipient_email = resume_data['email']

            # Create email body
            email_body = f"""
New Contact Form Submission

From: {name}
Email: {email}
Subject: {subject}

Message:
{message}

---
This email was sent from your resume website contact form.
"""

            # Send email to resume owner
            msg = Message(
                subject=f"New Contact: {subject}",
                recipients=[recipient_email],
                body=email_body,
                reply_to=email
            )
            mail.send(msg)

            # Send confirmation email to visitor
            confirmation_body = f"""
Hello {name},

Thank you for reaching out! I have received your message and will get back to you soon.

Your Message:
Subject: {subject}
Message: {message}

Best regards,
{resume_data['name']}
{resume_data['email']}
{resume_data['phone']}
"""

            confirmation_msg = Message(
                subject="Thank you for contacting me!",
                recipients=[email],
                body=confirmation_body
            )
            mail.send(confirmation_msg)

            return jsonify({
                'success': True,
                'message': 'Thank you! Your message has been sent successfully. I will get back to you soon.'
            }), 200

        except Exception as email_error:
            print(f"Email Error: {str(email_error)}")
            # Even if email fails, message was stored
            return jsonify({
                'success': True,
                'message': 'Your message has been received. (Email sending temporarily unavailable, but your message was stored)'
            }), 200

    except Exception as e:
        print(f"Contact Error: {str(e)}")
        return jsonify({
            'success': False,
            'message': 'An error occurred. Please try again later.'
        }), 500

@app.route('/messages')
def get_messages():
    # In production, add authentication here
    return jsonify(messages)

@app.template_filter('format_date')
def format_date(date_string):
    return date_string

# Export app for Vercel
handler = app


