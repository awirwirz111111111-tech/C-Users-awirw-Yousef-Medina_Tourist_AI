from flask import Flask, request, jsonify, render_template_string
from flask_cors import CORS
import json
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Data file to store feedback
FEEDBACK_FILE = 'medina_feedback_data.json'

def load_feedback():
    """Load feedback from JSON file"""
    if os.path.exists(FEEDBACK_FILE):
        with open(FEEDBACK_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_feedback(feedback_list):
    """Save feedback to JSON file"""
    with open(FEEDBACK_FILE, 'w', encoding='utf-8') as f:
        json.dump(feedback_list, f, ensure_ascii=False, indent=2)

# Place information
PLACES = {
    "1": {"name": "Masjid al-Nabawi", "desc": "The holiest mosque in Islam, containing the tomb of Prophet Muhammad"},
    "2": {"name": "Quba Mosque", "desc": "The first mosque ever built in Islamic history"},
    "3": {"name": "Mount Uhud", "desc": "Historic mountain where the Battle of Uhud took place"},
    "4": {"name": "Masjid al-Qiblatain", "desc": "The mosque with two mihrabs"},
    "5": {"name": "Badr Battle Site", "desc": "Location of the first major Islamic military victory"},
    "6": {"name": "Islamic University of Medina", "desc": "Premier institution for Islamic studies"},
    "7": {"name": "Masjid Abu Bakr As-Siddiq", "desc": "Historic mosque with the grave of Abu Bakr"},
    "8": {"name": "Masjid Umar", "desc": "Historic mosque associated with Umar ibn al-Khattab"},
    "9": {"name": "Jannat al-Baqi", "desc": "One of the earliest Islamic cemeteries"},
    "10": {"name": "Masjid al-Ghamama", "desc": "Historic prayer ground used by Prophet Muhammad"},
    "11": {"name": "Dar al-Madinah Museum", "desc": "Museum showcasing Islamic heritage"},
    "12": {"name": "Al-Madinah Museum", "desc": "State-of-the-art museum with Islamic collections"}
}

@app.route('/api/submit-feedback', methods=['POST'])
def submit_feedback():
    """API endpoint to submit feedback"""
    try:
        data = request.json
        
        # Validate required fields
        if not data.get('placeId') or not data.get('rating'):
            return jsonify({'success': False, 'message': 'Missing required fields'}), 400
        
        # Create feedback object
        feedback = {
            'id': datetime.now().timestamp(),
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'placeId': data.get('placeId'),
            'placeName': PLACES.get(str(data.get('placeId')), {}).get('name', 'Unknown'),
            'name': data.get('name', 'Anonymous'),
            'email': data.get('email', ''),
            'rating': int(data.get('rating')),
            'feedback': data.get('feedback', ''),
            'ipAddress': request.remote_addr
        }
        
        # Load existing feedback
        all_feedback = load_feedback()
        all_feedback.append(feedback)
        
        # Save to file
        save_feedback(all_feedback)
        
        return jsonify({'success': True, 'message': 'Feedback submitted successfully', 'id': feedback['id']}), 201
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/feedback', methods=['GET'])
def get_feedback():
    """API endpoint to get all feedback"""
    try:
        all_feedback = load_feedback()
        return jsonify({'success': True, 'data': all_feedback, 'count': len(all_feedback)}), 200
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/feedback/<place_id>', methods=['GET'])
def get_place_feedback(place_id):
    """API endpoint to get feedback for a specific place"""
    try:
        all_feedback = load_feedback()
        place_feedback = [f for f in all_feedback if str(f.get('placeId')) == str(place_id)]
        
        # Calculate stats
        if place_feedback:
            avg_rating = sum(f['rating'] for f in place_feedback) / len(place_feedback)
        else:
            avg_rating = 0
        
        return jsonify({
            'success': True,
            'placeId': place_id,
            'placeName': PLACES.get(place_id, {}).get('name', 'Unknown'),
            'data': place_feedback,
            'count': len(place_feedback),
            'avgRating': round(avg_rating, 1)
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """API endpoint to get overall statistics"""
    try:
        all_feedback = load_feedback()
        
        if not all_feedback:
            return jsonify({
                'success': True,
                'totalFeedback': 0,
                'avgRating': 0,
                'topPlace': None
            }), 200
        
        # Calculate stats
        total = len(all_feedback)
        avg_rating = sum(f['rating'] for f in all_feedback) / total
        
        # Find top rated place
        place_ratings = {}
        for f in all_feedback:
            place_id = f.get('placeId')
            if place_id not in place_ratings:
                place_ratings[place_id] = []
            place_ratings[place_id].append(f['rating'])
        
        top_place = None
        top_rating = 0
        for place_id, ratings in place_ratings.items():
            avg = sum(ratings) / len(ratings)
            if avg > top_rating:
                top_rating = avg
                top_place = place_id
        
        return jsonify({
            'success': True,
            'totalFeedback': total,
            'avgRating': round(avg_rating, 1),
            'topPlace': PLACES.get(str(top_place), {}).get('name', 'Unknown') if top_place else None,
            'topPlaceRating': round(top_rating, 1) if top_place else 0
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/', methods=['GET'])
def home():
    """Home page - redirect to admin dashboard"""
    return redirect('/admin')

@app.route('/admin', methods=['GET'])
def admin():
    """Admin dashboard to view all feedback"""
    html = '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Medina Tourism - Admin Dashboard</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }

            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                padding: 20px;
            }

            .container {
                max-width: 1400px;
                margin: 0 auto;
            }

            .header {
                background: white;
                padding: 30px;
                border-radius: 15px;
                margin-bottom: 30px;
                box-shadow: 0 10px 40px rgba(0,0,0,0.2);
                text-align: center;
            }

            .header h1 {
                color: #667eea;
                font-size: 2.5em;
                margin-bottom: 10px;
            }

            .header p {
                color: #666;
                font-size: 1.1em;
            }

            .stats {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
                gap: 20px;
                margin-bottom: 30px;
            }

            .stat-card {
                background: white;
                padding: 25px;
                border-radius: 12px;
                box-shadow: 0 5px 20px rgba(0,0,0,0.1);
                text-align: center;
            }

            .stat-number {
                font-size: 2.5em;
                color: #667eea;
                font-weight: bold;
                margin-bottom: 10px;
            }

            .stat-label {
                color: #666;
                font-size: 1em;
            }

            .tabs {
                display: flex;
                gap: 10px;
                margin-bottom: 20px;
                background: white;
                padding: 15px;
                border-radius: 12px;
                box-shadow: 0 5px 20px rgba(0,0,0,0.1);
                flex-wrap: wrap;
            }

            .tab-btn {
                padding: 10px 20px;
                background: #f0f0f0;
                border: 2px solid transparent;
                border-radius: 8px;
                cursor: pointer;
                font-weight: bold;
                color: #666;
                transition: all 0.3s;
            }

            .tab-btn.active {
                background: #667eea;
                color: white;
                border-color: #667eea;
            }

            .tab-btn:hover {
                background: #e0e0e0;
            }

            .tab-btn.active:hover {
                background: #764ba2;
            }

            .tab-content {
                display: none;
                background: white;
                padding: 30px;
                border-radius: 12px;
                box-shadow: 0 5px 20px rgba(0,0,0,0.1);
            }

            .tab-content.active {
                display: block;
            }

            .feedback-item {
                background: #f8f9fa;
                padding: 20px;
                border-radius: 8px;
                margin-bottom: 15px;
                border-left: 5px solid #667eea;
            }

            .feedback-header {
                display: flex;
                justify-content: space-between;
                align-items: center;
                margin-bottom: 15px;
            }

            .feedback-name {
                font-weight: bold;
                font-size: 1.1em;
                color: #333;
            }

            .feedback-rating {
                font-size: 1.3em;
                color: #ffc107;
            }

            .feedback-place {
                color: #667eea;
                font-weight: bold;
                margin-bottom: 10px;
            }

            .feedback-text {
                color: #555;
                line-height: 1.6;
                margin-bottom: 10px;
            }

            .feedback-meta {
                font-size: 0.85em;
                color: #999;
            }

            .place-filter {
                display: grid;
                grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
                gap: 10px;
                margin-bottom: 20px;
            }

            .place-btn {
                padding: 10px;
                background: #f0f0f0;
                border: 2px solid transparent;
                border-radius: 8px;
                cursor: pointer;
                font-weight: bold;
                transition: all 0.3s;
                color: #666;
            }

            .place-btn.active {
                background: #667eea;
                color: white;
                border-color: #764ba2;
            }

            .place-btn:hover {
                background: #e0e0e0;
            }

            .loading {
                text-align: center;
                padding: 40px;
                color: #666;
            }

            .spinner {
                border: 4px solid #f3f3f3;
                border-top: 4px solid #667eea;
                border-radius: 50%;
                width: 40px;
                height: 40px;
                animation: spin 1s linear infinite;
                margin: 0 auto 20px;
            }

            @keyframes spin {
                0% { transform: rotate(0deg); }
                100% { transform: rotate(360deg); }
            }

            .chart {
                margin-top: 30px;
                padding: 20px;
                background: #f8f9fa;
                border-radius: 8px;
            }

            .search-box {
                width: 100%;
                padding: 12px;
                border: 2px solid #e0e0e0;
                border-radius: 8px;
                font-size: 1em;
                margin-bottom: 20px;
            }

            .search-box:focus {
                outline: none;
                border-color: #667eea;
            }

            .no-data {
                text-align: center;
                padding: 40px;
                color: #999;
                font-size: 1.1em;
            }

            @media (max-width: 768px) {
                .header h1 {
                    font-size: 1.8em;
                }

                .stats {
                    grid-template-columns: 1fr;
                }

                .tabs {
                    flex-direction: column;
                }

                .place-filter {
                    grid-template-columns: repeat(2, 1fr);
                }
            }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🕌 Medina Tourism Admin Dashboard</h1>
                <p>View and manage all visitor feedback</p>
            </div>

            <div class="stats" id="stats">
                <div class="loading">
                    <div class="spinner"></div>
                    Loading statistics...
                </div>
            </div>

            <div class="tabs">
                <button class="tab-btn active" onclick="switchTab('all-feedback')">📋 All Feedback</button>
                <button class="tab-btn" onclick="switchTab('by-place')">📍 By Place</button>
                <button class="tab-btn" onclick="switchTab('analytics')">📊 Analytics</button>
            </div>

            <!-- All Feedback Tab -->
            <div id="all-feedback" class="tab-content active">
                <h2>All Visitor Feedback</h2>
                <input type="text" id="searchBox" class="search-box" placeholder="Search by name, email, or feedback...">
                <div id="allFeedbackContainer" class="loading">
                    <div class="spinner"></div>
                    Loading feedback...
                </div>
            </div>

            <!-- By Place Tab -->
            <div id="by-place" class="tab-content">
                <h2>Feedback By Place</h2>
                <div class="place-filter" id="placeFilter"></div>
                <div id="byPlaceContainer" class="loading">
                    <div class="spinner"></div>
                    Loading places...
                </div>
            </div>

            <!-- Analytics Tab -->
            <div id="analytics" class="tab-content">
                <h2>Analytics & Insights</h2>
                <div id="analyticsContainer" class="loading">
                    <div class="spinner"></div>
                    Loading analytics...
                </div>
            </div>
        </div>

        <script>
            let allFeedback = [];

            async function loadStats() {
                try {
                    const res = await fetch('/api/stats');
                    const data = await res.json();

                    if (data.success) {
                        const statsHtml = `
                            <div class="stat-card">
                                <div class="stat-number">${data.totalFeedback}</div>
                                <div class="stat-label">Total Feedback</div>
                            </div>
                            <div class="stat-card">
                                <div class="stat-number">${data.avgRating}</div>
                                <div class="stat-label">Average Rating</div>
                            </div>
                            <div class="stat-card">
                                <div class="stat-number">${data.topPlace || 'N/A'}</div>
                                <div class="stat-label">Top Rated Place</div>
                            </div>
                        `;
                        document.getElementById('stats').innerHTML = statsHtml;
                    }
                } catch (e) {
                    console.error(e);
                }
            }

            async function loadAllFeedback() {
                try {
                    const res = await fetch('/api/feedback');
                    const data = await res.json();

                    if (data.success) {
                        allFeedback = data.data.sort((a, b) => new Date(b.timestamp) - new Date(a.timestamp));
                        displayAllFeedback(allFeedback);
                    }
                } catch (e) {
                    console.error(e);
                    document.getElementById('allFeedbackContainer').innerHTML = '<p class="no-data">Error loading feedback</p>';
                }
            }

            function displayAllFeedback(feedback) {
                if (feedback.length === 0) {
                    document.getElementById('allFeedbackContainer').innerHTML = '<p class="no-data">No feedback yet</p>';
                    return;
                }

                const html = feedback.map(f => `
                    <div class="feedback-item">
                        <div class="feedback-header">
                            <span class="feedback-name">${f.name}</span>
                            <span class="feedback-rating">${'⭐'.repeat(f.rating)}</span>
                        </div>
                        <div class="feedback-place">${f.placeName}</div>
                        <div class="feedback-text">"${f.feedback || 'No comment'}"</div>
                        <div class="feedback-meta">
                            ${f.email ? `📧 ${f.email} | ` : ''}
                            📅 ${f.timestamp}
                        </div>
                    </div>
                `).join('');

                document.getElementById('allFeedbackContainer').innerHTML = html;
            }

            function filterFeedback(text) {
                const filtered = allFeedback.filter(f => 
                    f.name.toLowerCase().includes(text.toLowerCase()) ||
                    f.email.toLowerCase().includes(text.toLowerCase()) ||
                    f.feedback.toLowerCase().includes(text.toLowerCase()) ||
                    f.placeName.toLowerCase().includes(text.toLowerCase())
                );
                displayAllFeedback(filtered);
            }

            async function loadByPlace() {
                try {
                    const res = await fetch('/api/feedback');
                    const data = await res.json();

                    if (data.success) {
                        const places = {};
                        data.data.forEach(f => {
                            if (!places[f.placeId]) {
                                places[f.placeId] = [];
                            }
                            places[f.placeId].push(f);
                        });

                        // Display place filter buttons
                        const placesHtml = Object.keys(places).map(placeId => `
                            <button class="place-btn" onclick="showPlaceFeedback('${placeId}')">
                                ${places[placeId][0].placeName} (${places[placeId].length})
                            </button>
                        `).join('');
                        document.getElementById('placeFilter').innerHTML = placesHtml;

                        // Show first place by default
                        if (Object.keys(places).length > 0) {
                            showPlaceFeedback(Object.keys(places)[0]);
                        }
                    }
                } catch (e) {
                    console.error(e);
                }
            }

            async function showPlaceFeedback(placeId) {
                try {
                    const res = await fetch(`/api/feedback/${placeId}`);
                    const data = await res.json();

                    if (data.success) {
                        // Highlight active place button
                        document.querySelectorAll('.place-btn').forEach(btn => {
                            btn.classList.remove('active');
                        });
                        event.target.classList.add('active');

                        // Display feedback
                        const feedbackSorted = data.data.sort((a, b) => new Date(b.timestamp) - new Date(a.timestamp));
                        const html = `
                            <h3>${data.placeName}</h3>
                            <p style="color: #666; margin-bottom: 20px;">⭐ Average Rating: ${data.avgRating}/5 | Total Reviews: ${data.count}</p>
                            ${feedbackSorted.map(f => `
                                <div class="feedback-item">
                                    <div class="feedback-header">
                                        <span class="feedback-name">${f.name}</span>
                                        <span class="feedback-rating">${'⭐'.repeat(f.rating)}</span>
                                    </div>
                                    <div class="feedback-text">"${f.feedback || 'No comment'}"</div>
                                    <div class="feedback-meta">
                                        ${f.email ? `📧 ${f.email} | ` : ''}
                                        📅 ${f.timestamp}
                                    </div>
                                </div>
                            `).join('')}
                        `;
                        document.getElementById('byPlaceContainer').innerHTML = html;
                    }
                } catch (e) {
                    console.error(e);
                }
            }

            async function loadAnalytics() {
                try {
                    const res = await fetch('/api/feedback');
                    const data = await res.json();

                    if (data.success) {
                        const feedback = data.data;
                        const places = {};
                        let ratingDistribution = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0};

                        feedback.forEach(f => {
                            if (!places[f.placeName]) {
                                places[f.placeName] = {count: 0, totalRating: 0};
                            }
                            places[f.placeName].count++;
                            places[f.placeName].totalRating += f.rating;
                            ratingDistribution[f.rating]++;
                        });

                        const sortedPlaces = Object.entries(places)
                            .map(([name, data]) => ({
                                name,
                                avg: (data.totalRating / data.count).toFixed(1),
                                count: data.count
                            }))
                            .sort((a, b) => b.avg - a.avg);

                        const analyticsHtml = `
                            <h3>Place Rankings</h3>
                            <div style="margin-bottom: 30px;">
                                ${sortedPlaces.map((p, i) => `
                                    <div style="padding: 15px; background: #f8f9fa; border-radius: 8px; margin-bottom: 10px;">
                                        <strong>#${i+1} ${p.name}</strong>
                                        <div style="display: flex; justify-content: space-between; margin-top: 8px;">
                                            <span>⭐ ${p.avg}/5</span>
                                            <span>${p.count} reviews</span>
                                        </div>
                                    </div>
                                `).join('')}
                            </div>

                            <h3>Rating Distribution</h3>
                            <div style="margin-bottom: 30px;">
                                ${[5, 4, 3, 2, 1].map(rating => `
                                    <div style="padding: 10px; margin-bottom: 10px;">
                                        <div style="display: flex; align-items: center; gap: 10px;">
                                            <span style="width: 50px;">⭐${rating}: </span>
                                            <div style="flex: 1; background: #e0e0e0; border-radius: 4px; height: 20px; overflow: hidden;">
                                                <div style="background: #667eea; height: 100%; width: ${(ratingDistribution[rating] / Math.max(...Object.values(ratingDistribution)) || 1) * 100}%;"></div>
                                            </div>
                                            <span style="width: 50px; text-align: right;">${ratingDistribution[rating]}</span>
                                        </div>
                                    </div>
                                `).join('')}
                            </div>
                        `;
                        document.getElementById('analyticsContainer').innerHTML = analyticsHtml;
                    }
                } catch (e) {
                    console.error(e);
                }
            }

            function switchTab(tabName) {
                document.querySelectorAll('.tab-content').forEach(tab => tab.classList.remove('active'));
                document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
                
                document.getElementById(tabName).classList.add('active');
                event.target.classList.add('active');

                if (tabName === 'all-feedback') loadAllFeedback();
                if (tabName === 'by-place') loadByPlace();
                if (tabName === 'analytics') loadAnalytics();
            }

            // Initialize
            document.getElementById('searchBox').addEventListener('keyup', (e) => {
                filterFeedback(e.target.value);
            });

            loadStats();
            loadAllFeedback();

            // Refresh data every 30 seconds
            setInterval(() => {
                loadStats();
            }, 30000);
        </script>
    </body>
    </html>
    '''
    return render_template_string(html)

if __name__ == '__main__':
    print("🚀 Medina Tourism Backend Server")
    print("📍 Admin Dashboard: http://localhost:5000/admin")
    print("📝 Feedback API: http://localhost:5000/api/feedback")
    print("")
    app.run(debug=True, host='0.0.0.0', port=5000)
