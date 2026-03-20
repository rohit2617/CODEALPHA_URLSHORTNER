from flask import Blueprint, render_template, request, redirect, jsonify # type: ignore
from . import db
from .models import URL

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def index():
    """Serves the beautiful homepage"""
    return render_template('index.html')


@main_bp.route('/api/shorten', methods=['POST'])
def shorten_url():
    """Accepts long URL and returns short URL"""
    data = request.get_json()
    long_url = data.get('url')

    if not long_url:
        return jsonify({"error": "URL is required"}), 400

    # Add https:// if missing
    if not long_url.startswith(('http://', 'https://')):
        long_url = 'https://' + long_url

    short_code = URL.generate_short_code()
    
    new_url = URL(short_code=short_code, original_url=long_url)
    db.session.add(new_url)
    db.session.commit()

    short_url = request.host_url.rstrip('/') + '/' + short_code
    return jsonify({
        "short_url": short_url,
        "original_url": long_url,
        "short_code": short_code
    })


@main_bp.route('/<short_code>')
def redirect_url(short_code):
    """Redirects short URL to original long URL"""
    url_entry = URL.query.filter_by(short_code=short_code).first()
    if url_entry:
        return redirect(url_entry.original_url)
    return "Link not found ❌", 404