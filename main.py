from flask import Flask, render_template, request, redirect, url_for
import re
import os
from dotenv import load_dotenv
from services import sheets_service, TelegramService

# Load environment variables
load_dotenv()

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/case-studies')
def case_studies():
    return render_template('case_studies.html')

@app.route('/pricing')
def pricing():
    return render_template('pricing.html')

@app.route('/our-team')
def our_team():
    return render_template('our_team.html')

@app.route('/privacy-policy')
def privacy_policy():
    return render_template('privacy_policy.html')

@app.route('/terms-of-service')
def terms_of_service():
    return render_template('terms_of_service.html')

@app.route('/services')
def services():
    return render_template('services.html')

from data import get_articles

# ... (rest of imports)

# ...

@app.route('/news')
def news():
    articles = get_articles()
    return render_template('news.html', articles=articles)

@app.route('/news/<slug>')
def article(slug):
    articles = get_articles()
    article = articles.get(slug)
    if not article:
        return render_template('404.html'), 404
    return render_template('article.html', article=article)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']
        package = request.form.get('package', 'Custom')

        # Email validation regex
        email_pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
        if not re.match(email_pattern, email):
            error = "Please enter a valid email address (e.g., user@example.com)."
            return render_template('contact.html', error=error)

        # --- Google Sheets ---
        sheets_service.append_contact_data(name, email, message, package)

        # --- Telegram notification ---
        TelegramService.send_notification(name, email, message, package)

        return render_template('thank_you.html')

    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True)
