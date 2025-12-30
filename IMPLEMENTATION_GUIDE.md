# QR Code & Feedback System - Implementation Guide

## Quick Start

### 1. Frontend Setup (Web App)
The main application is in `qr-feedback-complete.html` - a single-page application with 4 screens:

**Screen 1: QR Code Generation**
- Admin/Manager view
- Select a place
- Generate and download QR codes
- Print for display at locations

**Screen 2: Place Selection**
- Tourist view
- Browse all places
- Search functionality
- See average ratings

**Screen 3: Feedback Form**
- Rate the place (1-5 stars)
- Write optional review
- Anonymous submission option
- Form validation

**Screen 4: Reviews Display**
- View all reviews for a place
- Sorted by newest first
- Display author info and date

### 2. Backend Setup

#### Option A: Node.js + Express (Production-Ready)
```bash
npm install express cors body-parser qrcode
node backend-api.js
```

#### Option B: Python + Flask (Quick Setup)
```python
from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Database
places = []
feedback = []

@app.route('/api/feedback/submit', methods=['POST'])
def submit_feedback():
    data = request.json
    feedback_record = {
        'id': f'feedback-{datetime.now().timestamp()}',
        'placeId': data['placeId'],
        'rating': data['rating'],
        'reviewText': data['reviewText'],
        'timestamp': datetime.now().isoformat(),
        'anonymous': data.get('anonymous', False)
    }
    feedback.append(feedback_record)
    return jsonify({'success': True, 'feedbackId': feedback_record['id']})

@app.route('/api/feedback/place/<place_id>', methods=['GET'])
def get_feedback(place_id):
    place_feedback = [f for f in feedback if f['placeId'] == place_id]
    return jsonify({
        'placeId': place_id,
        'total': len(place_feedback),
        'feedback': place_feedback
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
```

#### Option C: Firebase (Serverless)
```javascript
// Frontend: Submit to Firebase
firebase.firestore().collection('feedback').add({
    placeId: 'mosque-001',
    rating: 5,
    reviewText: 'Amazing!',
    timestamp: firebase.firestore.FieldValue.serverTimestamp(),
    anonymous: true
}).then(docRef => {
    console.log('Feedback submitted:', docRef.id);
});

// Read feedback
firebase.firestore()
    .collection('feedback')
    .where('placeId', '==', 'mosque-001')
    .orderBy('timestamp', 'desc')
    .onSnapshot(snapshot => {
        snapshot.forEach(doc => {
            console.log(doc.data());
        });
    });
```

---

## System Architecture

### Data Flow

```
1. Tourist scans QR code
   ↓
2. Opens URL: https://yourdomain.com/app?place=mosque-001
   ↓
3. Frontend loads place details
   ↓
4. Fetches existing reviews: GET /api/feedback/place/mosque-001
   ↓
5. User fills feedback form
   ↓
6. Submit: POST /api/feedback/submit
   ↓
7. Backend validates & stores
   ↓
8. Updates average rating
   ↓
9. Response confirms to user
```

### Database Schema

#### Places Collection
```javascript
{
  id: "mosque-001",
  name: "Al-Masjid Al-Nabawi",
  description: "Prophet's Mosque",
  category: "Mosque",
  coordinates: { lat: 24.4672, lng: 39.6067 },
  hours: "24/7",
  image: "url",
  averageRating: 4.8,
  reviewCount: 245,
  createdAt: "2025-01-01T00:00:00Z"
}
```

#### Feedback Collection
```javascript
{
  id: "feedback-1703484240150",
  placeId: "mosque-001",
  rating: 5,
  reviewText: "Amazing place!",
  timestamp: "2025-12-25T10:30:00Z",
  anonymous: true,
  userId: null,  // null if anonymous
  ipHash: "hash123",  // for spam detection
  flagged: false,
  flaggedAt: null,
  helpful: 5  // number of helpful votes
}
```

#### QR Codes Collection
```javascript
{
  id: "qr-1703484240150",
  placeId: "mosque-001",
  url: "https://yourdomain.com/app?place=mosque-001",
  generatedAt: "2025-12-25T10:30:00Z",
  expiresAt: null,  // optional expiration
  scans: 42,
  lastScannedAt: "2025-12-25T15:45:00Z"
}
```

---

## API Endpoints

### QR Code Endpoints

**Generate QR Code**
```
POST /api/qr/generate
Content-Type: application/json

{
  "placeId": "mosque-001"
}

Response:
{
  "success": true,
  "qrCode": {
    "id": "qr-1234567890",
    "placeId": "mosque-001",
    "url": "https://yourdomain.com/app?place=mosque-001",
    "generatedAt": "2025-12-25T10:30:00Z"
  },
  "qrImage": "[Base64 PNG data]"
}
```

**Get All QR Codes**
```
GET /api/qr/all

Response:
{
  "total": 6,
  "qrCodes": [...]
}
```

### Feedback Endpoints

**Submit Feedback**
```
POST /api/feedback/submit
Content-Type: application/json

{
  "placeId": "mosque-001",
  "rating": 5,
  "reviewText": "Beautiful mosque!",
  "anonymous": true,
  "userId": "user-123"  // omit if anonymous
}

Response:
{
  "success": true,
  "message": "Feedback submitted successfully",
  "feedbackId": "feedback-1234567890"
}
```

**Get Feedback for Place**
```
GET /api/feedback/place/mosque-001?page=1&limit=10&sort=newest

Response:
{
  "success": true,
  "placeId": "mosque-001",
  "total": 245,
  "page": 1,
  "limit": 10,
  "totalPages": 25,
  "feedback": [
    {
      "id": "feedback-1234",
      "rating": 5,
      "reviewText": "Amazing!",
      "timestamp": "2025-12-25T10:30:00Z",
      "anonymous": true
    },
    ...
  ]
}
```

**Get Rating Summary**
```
GET /api/feedback/rating/mosque-001

Response:
{
  "placeId": "mosque-001",
  "averageRating": 4.8,
  "totalReviews": 245,
  "ratingDistribution": {
    "1": 2,
    "2": 5,
    "3": 15,
    "4": 82,
    "5": 141
  },
  "percentages": {
    "1": 1,
    "2": 2,
    "3": 6,
    "4": 33,
    "5": 58
  }
}
```

### Place Endpoints

**Get All Places**
```
GET /api/places/all

Response:
{
  "total": 6,
  "places": [
    {
      "id": "mosque-001",
      "name": "Al-Masjid Al-Nabawi",
      "description": "...",
      "averageRating": 4.8,
      "reviewCount": 245
    },
    ...
  ]
}
```

**Search Places**
```
GET /api/places/search?q=mosque

Response:
{
  "total": 2,
  "places": [...]
}
```

### Admin Endpoints

**Get Dashboard Stats**
```
GET /api/admin/stats
Authorization: Bearer [admin_token]

Response:
{
  "totalPlaces": 6,
  "totalFeedback": 1245,
  "totalQRCodes": 6,
  "averageRating": 4.6,
  "placeBreakdown": [
    {
      "placeId": "mosque-001",
      "placeName": "Al-Masjid Al-Nabawi",
      "reviewCount": 245,
      "averageRating": 4.8
    },
    ...
  ]
}
```

**Get All Feedback (Admin)**
```
GET /api/admin/feedback/all?filter=all&sort=newest
Authorization: Bearer [admin_token]

Response:
{
  "total": 1245,
  "feedback": [...]
}
```

**Flag Inappropriate Feedback**
```
POST /api/admin/feedback/feedback-1234/flag
Authorization: Bearer [admin_token]

Response:
{
  "success": true,
  "message": "Feedback flagged for review"
}
```

---

## Security Implementation

### Input Validation
```javascript
// Frontend
function validateReview(review) {
    if (review.length === 0 || review.length > 500) {
        return false;
    }
    return true;
}

// Backend
function sanitizeInput(text) {
    return text
        .replace(/<[^>]*>/g, '')  // Remove HTML tags
        .replace(/[<>]/g, '')     // Remove angle brackets
        .trim();
}
```

### Rate Limiting
```javascript
// Max 10 feedback submissions per IP per minute
const rateLimit = {};

function isRateLimited(ip) {
    const now = Date.now();
    if (!rateLimit[ip]) rateLimit[ip] = [];
    
    rateLimit[ip] = rateLimit[ip].filter(time => now - time < 60000);
    
    if (rateLimit[ip].length >= 10) return true;
    
    rateLimit[ip].push(now);
    return false;
}
```

### Spam Detection
```javascript
// Check for duplicate submissions
function isDuplicate(placeId, ipHash, timeWindow = 3600000) {
    const recentFeedback = feedback.filter(f =>
        f.placeId === placeId &&
        f.ipHash === ipHash &&
        Date.now() - new Date(f.timestamp) < timeWindow
    );
    return recentFeedback.length > 0;
}
```

---

## Deployment Options

### Option 1: Vercel (Frontend + Serverless Backend)
```json
{
  "buildCommand": "echo 'Static HTML'",
  "outputDirectory": ".",
  "functions": {
    "api/**/*.js": {
      "runtime": "nodejs18.x"
    }
  }
}
```

### Option 2: Heroku (Backend API)
```bash
git init
git add .
git commit -m "Initial commit"
heroku create your-app-name
git push heroku main
```

### Option 3: Firebase Hosting + Cloud Functions
```bash
firebase init hosting
firebase init functions

# Hosting config
{
  "hosting": {
    "public": "public",
    "rewrites": [{
      "source": "/api/**",
      "function": "api"
    }]
  }
}
```

### Option 4: Docker Containerization
```dockerfile
FROM node:18
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
EXPOSE 3000
CMD ["node", "backend-api.js"]
```

---

## Performance Optimization

### 1. Caching
```javascript
// Cache ratings for 5 minutes
const ratingCache = new Map();
const CACHE_TTL = 5 * 60 * 1000;

function getRating(placeId) {
    if (ratingCache.has(placeId)) {
        const cached = ratingCache.get(placeId);
        if (Date.now() - cached.time < CACHE_TTL) {
            return cached.data;
        }
    }
    // Fetch and cache
}
```

### 2. Database Indexing
```sql
-- Create indexes for fast queries
CREATE INDEX idx_feedback_placeId ON feedback(placeId);
CREATE INDEX idx_feedback_timestamp ON feedback(timestamp DESC);
CREATE INDEX idx_feedback_rating ON feedback(rating);
CREATE INDEX idx_qrcode_placeId ON qrcode(placeId);
```

### 3. Pagination
```javascript
// Load 10 reviews at a time
const pageSize = 10;
const page = parseInt(req.query.page) || 1;
const skip = (page - 1) * pageSize;
const reviews = feedback.slice(skip, skip + pageSize);
```

### 4. Compression
```javascript
const compression = require('compression');
app.use(compression());
```

---

## Testing

### Unit Tests (Jest)
```javascript
describe('Feedback System', () => {
    test('should submit feedback with valid rating', () => {
        const feedback = {
            placeId: 'mosque-001',
            rating: 5,
            reviewText: 'Great!'
        };
        const result = validateFeedback(feedback);
        expect(result.isValid).toBe(true);
    });

    test('should reject invalid rating', () => {
        const feedback = {
            placeId: 'mosque-001',
            rating: 10,  // Invalid
            reviewText: 'Great!'
        };
        const result = validateFeedback(feedback);
        expect(result.isValid).toBe(false);
    });
});
```

### Integration Tests
```bash
# Start test server
npm run test:server

# Run API tests
npm run test:api
```

---

## Monitoring & Analytics

### Key Metrics to Track
1. **Feedback Volume**: Reviews per day/place
2. **Average Rating**: Overall and per place
3. **QR Code Scans**: Location tracking
4. **User Engagement**: Places visited
5. **Response Time**: API latency
6. **Error Rate**: Submission failures

### Dashboard Queries
```javascript
// Peak hours for a place
db.feedback.aggregate([
    { $match: { placeId: 'mosque-001' } },
    { $group: {
        _id: { $hour: '$timestamp' },
        count: { $sum: 1 }
    }},
    { $sort: { count: -1 } }
])

// Most reviewed places
db.feedback.aggregate([
    { $group: {
        _id: '$placeId',
        count: { $sum: 1 }
    }},
    { $sort: { count: -1 } },
    { $limit: 10 }
])
```

---

## Troubleshooting

### QR Code Not Scanning
- Ensure HTTPS is used
- Verify QR code size (minimum 100x100px)
- Test with multiple QR readers

### Feedback Not Submitting
- Check network connectivity
- Verify API endpoint is running
- Check browser console for errors
- Validate input data format

### Slow Performance
- Enable caching
- Add database indexes
- Implement pagination
- Use CDN for static assets

---

## Future Enhancements

1. **Photo Uploads**: Let users attach photos with reviews
2. **Sentiment Analysis**: Auto-detect positive/negative reviews
3. **AI Moderation**: Automatic spam/inappropriate content detection
4. **Multi-language**: Support for multiple languages
5. **Social Features**: Share reviews on social media
6. **Gamification**: Badges for frequent reviewers
7. **Real-time Updates**: WebSocket for live rating updates
8. **Mobile App**: Native iOS/Android application
