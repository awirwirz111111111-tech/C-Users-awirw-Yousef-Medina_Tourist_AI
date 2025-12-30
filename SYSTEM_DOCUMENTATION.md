# Tourism App QR Code & Feedback System

## System Overview

The QR Code & Feedback System is a comprehensive tourist engagement platform that allows tourists to:
1. **Scan QR codes** at landmarks to access the app
2. **Browse and search** places (attractions, restaurants, landmarks)
3. **Submit feedback** with star ratings and reviews
4. **View crowd-sourced ratings** and reviews for each place

### Architecture Diagram

```
┌─────────────────────────────────────────┐
│   QR Code (Physical at Location)        │
│   Links to: app.com?place=mosque-001    │
└──────────────┬──────────────────────────┘
               │ Scans with phone camera
               ▼
┌─────────────────────────────────────────┐
│   Web App Loads with Place ID           │
│   - Displays place details              │
│   - Shows existing ratings/reviews      │
│   - Prompts for user feedback           │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│   User Submits Feedback                 │
│   - Star rating (1-5)                   │
│   - Review text (optional)              │
│   - Anonymous option                    │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│   Backend Storage (Firebase/DB)         │
│   - Store feedback                      │
│   - Calculate average rating            │
│   - Return aggregated data              │
└─────────────────────────────────────────┘
```

## Key Components

### 1. QR Code Generation
- **Libraries**: `qrcode.js` or `html5-qrcode`
- **Content Format**: `https://yourdomain.com/feedback?place=place-id`
- **Uniqueness**: Each place gets a unique place ID
- **Scalability**: Dynamic generation from place database

### 2. Place Selection Screen
- **List View**: Scrollable list of all tourist places
- **Search**: Real-time search filtering
- **Place Details**: 
  - Name, description, hours
  - Location coordinates
  - Current average rating
  - Number of reviews

### 3. Feedback System
- **Rating**: Star selection (1-5 stars)
- **Review**: Optional text (max 500 characters)
- **Anonymous**: Toggle option for user identity
- **Validation**: Input validation and user-friendly errors
- **Confirmation**: Success message after submission

### 4. Data Storage & Retrieval
- **Feedback Storage**: 
  - Place ID
  - Rating (1-5)
  - Review text
  - Timestamp
  - Anonymous flag
  - User ID (if not anonymous)

- **Aggregation**:
  - Average rating calculation
  - Review sorting (newest first)
  - Display summary stats

## Data Schema

### Places
```json
{
  "id": "mosque-001",
  "name": "Al-Masjid Al-Nabawi",
  "description": "The Prophet's Mosque",
  "category": "mosque",
  "coordinates": { "lat": 24.4672, "lng": 39.6067 },
  "hours": "24/7",
  "averageRating": 4.8,
  "reviewCount": 245
}
```

### Feedback
```json
{
  "id": "feedback-12345",
  "placeId": "mosque-001",
  "rating": 5,
  "reviewText": "Amazing experience!",
  "timestamp": "2025-12-25T10:30:00Z",
  "anonymous": true,
  "userId": "user-123" // null if anonymous
}
```

## Scalability Considerations

1. **Database Indexing**: Index on `placeId` and `timestamp` for fast queries
2. **Caching**: Cache average ratings with TTL of 5 minutes
3. **Pagination**: Show 10 reviews per page
4. **Batching**: Batch feedback submissions every 30 seconds
5. **CDN**: Host QR code images on CDN for fast delivery
6. **Rate Limiting**: Limit feedback submissions per IP/user to prevent spam

## Security

- **Input Validation**: Sanitize all text input
- **Rate Limiting**: Prevent spam submissions
- **HTTPS Only**: All communications encrypted
- **CORS**: Restrict API access to trusted domains
- **Admin Authentication**: Secure admin dashboard access

## User Flow

```
1. Tourist scans QR code at location
   ↓
2. App opens with place details
   ↓
3. User sees current rating & reviews
   ↓
4. User clicks "Leave Review"
   ↓
5. Feedback form opens
   ├─ Select star rating
   ├─ Write review (optional)
   └─ Choose anonymous or not
   ↓
6. Click "Submit"
   ↓
7. Feedback stored in database
   ↓
8. Average rating updates
   ↓
9. Success message shown
```

## Admin Dashboard Features

- View all feedback for each place
- Filter by rating (1-5 stars)
- Sort by date, rating, or helpfulness
- Moderate inappropriate reviews
- Export feedback reports
- View analytics (peak times, visitor trends)

---

See the implementation files for complete working code:
- `qr-code-system.html` - QR generation & display
- `place-selection.html` - Place browsing and search
- `feedback-system.html` - Feedback form and submission
- `qr-feedback-complete.html` - Full integrated system
