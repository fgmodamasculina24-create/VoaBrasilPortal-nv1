from app import app, db
from flask import render_template, request, redirect, url_for, flash, jsonify
from models import User, Application
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import re

@app.route('/')
def index():
    return render_template('index.html')



@app.route('/api/share/<platform>')
def share_api(platform):
    """API endpoint for social sharing"""
    url = request.url_root
    title = "Programa Voa Brasil - Governo Federal"
    description = "Programa Nacional de Transporte Aéreo Social do Governo Federal"
    
    share_urls = {
        'facebook': f'https://www.facebook.com/sharer/sharer.php?u={url}',
        'twitter': f'https://twitter.com/intent/tweet?url={url}&text={title}',
        'whatsapp': f'https://wa.me/?text={title} {url}',
        'link': url
    }
    
    return jsonify({'url': share_urls.get(platform, url)})

@app.errorhandler(404)
def page_not_found(error):
    return render_template('index.html'), 404

@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return render_template('index.html'), 500
