"""
Tourism App - Backend API (Python + Flask)

This is a complete backend implementation for the QR code and feedback system.
Install requirements: pip install flask flask-cors python-dotenv qrcode pillow

Run: python tourism_backend.py
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime, timedelta
from functools import wraps
import json
import os
import hashlib
import qrcode
from io import BytesIO
import base64

app = Flask(__name__)
CORS(app)

# ===== Configuration =====
DEBUG = os.getenv('DEBUG', 'True') == 'True'
RATE_LIMIT_ENABLED = os.getenv('RATE_LIMIT_ENABLED', 'True') == 'True'
MAX_REQUESTS_PER_MINUTE = 10
CACHE_TTL = 300  # 5 minutes

# ===== In-Memory Database (Replace with MongoDB/PostgreSQL in production) =====
database = {
    'places': [
        {
            'id': 'mosque-001',
            'name': 'Al-Masjid Al-Nabawi (Prophet\'s Mosque)',
            'description': 'The holiest mosque in Islam after Al-Masjid Al-Haram. Built by Prophet Muhammad, it houses his tomb.',
            'category': 'Mosque',
            'coordinates': {'lat': 24.4672, 'lng': 39.6067},
            'hours': '24/7 (Prayer times apply)',
            'image': 'https://...',
            'createdAt': datetime.now().isoformat()
        },
        {
            'id': 'museum-001',
            'name': 'Medina Museum',
            'description': 'Explore Islamic history and culture through artifacts and exhibits.',
            'category': 'Museum',
            'coordinates': {'lat': 24.4704, 'lng': 39.6070},
            'hours': '9:00 AM - 5:00 PM',
            'image': 'https://...',
            'createdAt': datetime.now().isoformat()
        },
        {
            'id': 'restaurant-001',
            'name': 'Al-Nakheel Restaurant',
            'description': 'Traditional Saudi cuisine with modern touches.',
            'category': 'Restaurant',
            'coordinates': {'lat': 24.4690, 'lng': 39.6080},
            'hours': '12:00 PM - 11:00 PM',
            'image': 'https://...',
            'createdAt': datetime.now().isoformat()
        }
    ],
    'feedback': [],
    'qr_codes': []
}

# ===== Rate Limiting =====
request_log = {}

def check_rate_limit(ip_address):
    """Check if IP has exceeded rate limit"""
    if not RATE_LIMIT_ENABLED:
        return True
    
    now = datetime.now()
    
    if ip_address not in request_log:
        request_log[ip_address] = []
    
    # Remove old requests (older than 1 minute)
    request_log[ip_address] = [
        req_time for req_time in request_log[ip_address]
        if now - req_time < timedelta(minutes=1)
    ]
    
    # Check limit
    if len(request_log[ip_address]) >= MAX_REQUESTS_PER_MINUTE:
        return False
    
    request_log[ip_address].append(now)
    return True

def rate_limit_decorator(f):
    """Decorator to enforce rate limiting"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        ip = request.remote_addr or request.headers.get('X-Forwarded-For', 'unknown')
        
        if not check_rate_limit(ip):
            return jsonify({'error': 'Rate limit exceeded. Maximum 10 requests per minute.'}), 429
        
        return f(*args, **kwargs)
    return decorated_function

# ===== Input Validation & Sanitization =====
def sanitize_text(text):
    """Sanitize user input"""
    if not isinstance(text, str):
        return ''
    
    # Remove HTML tags
    text = text.replace('<', '&lt;').replace('>', '&gt;')
    
    # Remove potentially harmful characters
    text = ''.join(c for c in text if ord(c) >= 32 or c in '\t\n\r')
    
    return text.strip()

def validate_feedback(data):
    """Validate feedback data"""
    errors = []
    
    # Check place ID
    place_id = data.get('placeId', '')
    if not place_id or not any(p['id'] == place_id for p in database['places']):
        errors.append('Invalid place ID')
    
    # Check rating
    rating = data.get('rating')
    if not isinstance(rating, int) or rating < 1 or rating > 5:
        errors.append('Rating must be an integer between 1 and 5')
    
    # Check review text
    review_text = data.get('reviewText', '')
    if review_text and len(review_text) > 500:
        errors.append('Review text cannot exceed 500 characters')
    
    return {
        'is_valid': len(errors) == 0,
        'errors': errors
    }

# ===== Helper Functions =====
def hash_ip(ip_address):
    """Hash IP address for privacy"""
    return hashlib.md5(ip_address.encode()).hexdigest()[:8]

def get_place_by_id(place_id):
    """Get place from database"""
    return next((p for p in database['places'] if p['id'] == place_id), None)

def calculate_rating_stats(place_id):
    """Calculate rating statistics for a place"""
    place_feedback = [f for f in database['feedback'] if f['placeId'] == place_id]
    
    if not place_feedback:
        return {
            'averageRating': 0,
            'totalReviews': 0,
            'ratingDistribution': {1: 0, 2: 0, 3: 0, 4: 0, 5: 0},
            'percentages': {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
        }
    
    ratings = [f['rating'] for f in place_feedback]
    avg_rating = sum(ratings) / len(ratings)
    
    distribution = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
    for rating in ratings:
        distribution[rating] += 1
    
    percentages = {
        r: round((distribution[r] / len(ratings)) * 100)
        for r in range(1, 6)
    }
    
    return {
        'averageRating': round(avg_rating, 1),
        'totalReviews': len(place_feedback),
        'ratingDistribution': distribution,
        'percentages': percentages
    }

# ===== QR CODE GENERATION =====
def generate_qr_image(url):
    """Generate QR code image"""
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color='black', back_color='white')
    
    # Convert to base64
    img_byte_arr = BytesIO()
    img.save(img_byte_arr, format='PNG')
    img_byte_arr.seek(0)
    img_base64 = base64.b64encode(img_byte_arr.getvalue()).decode()
    
    return f'data:image/png;base64,{img_base64}'

# ===== API ROUTES =====

# ===== Health Check =====
@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'ok',
        'timestamp': datetime.now().isoformat(),
        'service': 'Tourism API',
        'version': '1.0.0'
    })

# ===== QR CODE ENDPOINTS =====
@app.route('/api/qr/generate', methods=['POST'])
@rate_limit_decorator
def generate_qr_code():
    """Generate QR code for a place"""
    data = request.get_json()
    place_id = data.get('placeId')
    
    place = get_place_by_id(place_id)
    if not place:
        return jsonify({'error': 'Place not found'}), 404
    
    # Generate URL
    base_url = os.getenv('APP_URL', 'https://yourdomain.com')
    feedback_url = f'{base_url}/feedback?place={place_id}'
    
    # Generate QR code
    qr_id = f'qr-{int(datetime.now().timestamp() * 1000)}'
    qr_data = {
        'id': qr_id,
        'placeId': place_id,
        'placeName': place['name'],
        'url': feedback_url,
        'image': generate_qr_image(feedback_url),
        'generatedAt': datetime.now().isoformat(),
        'scans': 0
    }
    
    database['qr_codes'].append(qr_data)
    
    return jsonify({
        'success': True,
        'qrCode': {
            'id': qr_id,
            'placeId': place_id,
            'url': feedback_url,
            'generatedAt': qr_data['generatedAt']
        },
        'qrImage': qr_data['image']
    })

@app.route('/api/qr/all', methods=['GET'])
def get_all_qr_codes():
    """Get all QR codes"""
    return jsonify({
        'total': len(database['qr_codes']),
        'qrCodes': database['qr_codes']
    })

# ===== FEEDBACK ENDPOINTS =====
@app.route('/api/feedback/submit', methods=['POST'])
@rate_limit_decorator
def submit_feedback():
    """Submit feedback for a place"""
    data = request.get_json()
    
    # Validate
    validation = validate_feedback(data)
    if not validation['is_valid']:
        return jsonify({
            'error': 'Validation failed',
            'details': validation['errors']
        }), 400
    
    # Create feedback record
    feedback_id = f'feedback-{int(datetime.now().timestamp() * 1000)}'
    ip_address = request.remote_addr or request.headers.get('X-Forwarded-For', 'unknown')
    
    feedback_record = {
        'id': feedback_id,
        'placeId': data['placeId'],
        'rating': int(data['rating']),
        'reviewText': sanitize_text(data.get('reviewText', '')),
        'timestamp': datetime.now().isoformat(),
        'anonymous': data.get('anonymous', False),
        'userId': None if data.get('anonymous') else data.get('userId'),
        'ipHash': hash_ip(ip_address),
        'flagged': False,
        'helpful': 0
    }
    
    database['feedback'].append(feedback_record)
    
    return jsonify({
        'success': True,
        'message': 'Feedback submitted successfully',
        'feedbackId': feedback_id
    }), 201

@app.route('/api/feedback/place/<place_id>', methods=['GET'])
@rate_limit_decorator
def get_feedback_for_place(place_id):
    """Get feedback for a specific place"""
    place = get_place_by_id(place_id)
    if not place:
        return jsonify({'error': 'Place not found'}), 404
    
    page = request.args.get('page', 1, type=int)
    limit = request.args.get('limit', 10, type=int)
    sort = request.args.get('sort', 'newest')
    
    # Get feedback
    place_feedback = [f for f in database['feedback'] if f['placeId'] == place_id]
    
    # Sort
    if sort == 'newest':
        place_feedback.sort(key=lambda f: f['timestamp'], reverse=True)
    elif sort == 'highest':
        place_feedback.sort(key=lambda f: f['rating'], reverse=True)
    elif sort == 'lowest':
        place_feedback.sort(key=lambda f: f['rating'])
    
    # Paginate
    total = len(place_feedback)
    start = (page - 1) * limit
    end = start + limit
    paginated = place_feedback[start:end]
    
    return jsonify({
        'success': True,
        'placeId': place_id,
        'total': total,
        'page': page,
        'limit': limit,
        'totalPages': (total + limit - 1) // limit,
        'feedback': paginated
    })

@app.route('/api/feedback/rating/<place_id>', methods=['GET'])
def get_rating_summary(place_id):
    """Get rating summary for a place"""
    place = get_place_by_id(place_id)
    if not place:
        return jsonify({'error': 'Place not found'}), 404
    
    stats = calculate_rating_stats(place_id)
    
    return jsonify({
        'placeId': place_id,
        **stats
    })

# ===== PLACE ENDPOINTS =====
@app.route('/api/places/all', methods=['GET'])
@rate_limit_decorator
def get_all_places():
    """Get all places with ratings"""
    places_with_ratings = []
    
    for place in database['places']:
        stats = calculate_rating_stats(place['id'])
        places_with_ratings.append({
            **place,
            'averageRating': stats['averageRating'],
            'reviewCount': stats['totalReviews']
        })
    
    return jsonify({
        'total': len(places_with_ratings),
        'places': places_with_ratings
    })

@app.route('/api/places/search', methods=['GET'])
@rate_limit_decorator
def search_places():
    """Search places"""
    query = request.args.get('q', '').lower()
    
    if not query or len(query) < 2:
        return jsonify({'error': 'Search query must be at least 2 characters'}), 400
    
    results = [
        p for p in database['places']
        if query in p['name'].lower() or query in p['description'].lower() or query in p['category'].lower()
    ]
    
    return jsonify({
        'total': len(results),
        'query': query,
        'places': results
    })

# ===== ADMIN ENDPOINTS =====
@app.route('/api/admin/stats', methods=['GET'])
def get_admin_stats():
    """Get dashboard statistics"""
    place_breakdown = []
    
    for place in database['places']:
        stats = calculate_rating_stats(place['id'])
        place_breakdown.append({
            'placeId': place['id'],
            'placeName': place['name'],
            'reviewCount': stats['totalReviews'],
            'averageRating': stats['averageRating']
        })
    
    all_ratings = [f['rating'] for f in database['feedback']]
    overall_avg = sum(all_ratings) / len(all_ratings) if all_ratings else 0
    
    return jsonify({
        'totalPlaces': len(database['places']),
        'totalFeedback': len(database['feedback']),
        'totalQRCodes': len(database['qr_codes']),
        'averageRating': round(overall_avg, 1),
        'placeBreakdown': place_breakdown
    })

@app.route('/api/admin/feedback/all', methods=['GET'])
def get_all_feedback_admin():
    """Get all feedback (admin view)"""
    rating_filter = request.args.get('filter', 'all')
    sort = request.args.get('sort', 'newest')
    
    feedback = database['feedback'].copy()
    
    # Filter by rating
    if rating_filter != 'all':
        try:
            rating = int(rating_filter)
            feedback = [f for f in feedback if f['rating'] == rating]
        except ValueError:
            return jsonify({'error': 'Invalid filter'}), 400
    
    # Sort
    if sort == 'newest':
        feedback.sort(key=lambda f: f['timestamp'], reverse=True)
    elif sort == 'oldest':
        feedback.sort(key=lambda f: f['timestamp'])
    elif sort == 'rating':
        feedback.sort(key=lambda f: f['rating'], reverse=True)
    
    return jsonify({
        'total': len(feedback),
        'feedback': feedback
    })

@app.route('/api/admin/feedback/<feedback_id>/flag', methods=['POST'])
def flag_feedback(feedback_id):
    """Flag inappropriate feedback"""
    feedback = next((f for f in database['feedback'] if f['id'] == feedback_id), None)
    
    if not feedback:
        return jsonify({'error': 'Feedback not found'}), 404
    
    feedback['flagged'] = True
    feedback['flaggedAt'] = datetime.now().isoformat()
    
    return jsonify({
        'success': True,
        'message': 'Feedback flagged for review'
    })

# ===== ERROR HANDLERS =====
@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return jsonify({
        'error': 'Internal server error',
        'message': str(error) if DEBUG else 'An error occurred'
    }), 500

# ===== MAIN =====
if __name__ == '__main__':
    print("""
    ╔════════════════════════════════════════╗
    ║   Tourism API - Backend Server         ║
    ║   Running on http://localhost:5000     ║
    ╚════════════════════════════════════════╝
    
    Available Endpoints:
    
    QR Codes:
    ├─ POST   /api/qr/generate
    └─ GET    /api/qr/all
    
    Feedback:
    ├─ POST   /api/feedback/submit
    ├─ GET    /api/feedback/place/<place_id>
    └─ GET    /api/feedback/rating/<place_id>
    
    Places:
    ├─ GET    /api/places/all
    └─ GET    /api/places/search?q=query
    
    Admin:
    ├─ GET    /api/admin/stats
    ├─ GET    /api/admin/feedback/all
    └─ POST   /api/admin/feedback/<feedback_id>/flag
    
    Health:
    └─ GET    /api/health
    """)
    
    app.run(debug=DEBUG, host='0.0.0.0', port=5000)
