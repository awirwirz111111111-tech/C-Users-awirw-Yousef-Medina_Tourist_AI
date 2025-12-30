# QR Code & Feedback System - Pseudocode & Examples

This document provides pseudocode and algorithm examples for understanding the system flow.

---

## 1. QR Code Generation

### Frontend Pseudocode
```pseudocode
FUNCTION generateQRCode(placeId):
    // Get place details
    place = database.getPlace(placeId)
    IF place is NULL:
        SHOW_ERROR("Place not found")
        RETURN
    
    // Create URL with place ID
    url = "https://yourdomain.com/feedback?place=" + placeId
    
    // Generate QR code using QRCode library
    qrImage = QRCode.generate(url, {
        size: 200,
        quality: 'HIGH'
    })
    
    // Display QR code
    SHOW_ELEMENT(qrImage)
    
    RETURN qrImage

FUNCTION downloadQRCode():
    IF qrImage is NULL:
        SHOW_ERROR("Generate QR code first")
        RETURN
    
    // Get canvas element
    canvas = GET_ELEMENT("#qrCode canvas")
    
    // Convert to PNG
    pngData = canvas.toDataURL('image/png')
    
    // Create download link
    link = CREATE_ELEMENT("a")
    link.href = pngData
    link.download = place.name + "_QR.png"
    
    // Trigger download
    link.click()
```

### Backend Pseudocode
```pseudocode
ENDPOINT POST /api/qr/generate:
    placeId = REQUEST.body.placeId
    
    // Validate
    place = database.getPlace(placeId)
    IF place is NULL:
        RETURN ERROR(404, "Place not found")
    
    // Generate QR code
    url = BASE_URL + "/feedback?place=" + placeId
    qrImage = GENERATE_QR_CODE(url)
    qrImageBase64 = ENCODE_TO_BASE64(qrImage)
    
    // Store in database
    qrRecord = {
        id: "qr-" + CURRENT_TIMESTAMP(),
        placeId: placeId,
        url: url,
        generatedAt: CURRENT_TIMESTAMP()
    }
    database.insert('qrcodes', qrRecord)
    
    // Return response
    RETURN {
        success: true,
        qrCode: qrRecord,
        qrImage: qrImageBase64
    }
```

---

## 2. Place Selection & Search

### Frontend Pseudocode
```pseudocode
FUNCTION loadPlaces():
    // Fetch all places from API
    places = API_CALL("GET /api/places/all")
    
    IF places.total == 0:
        SHOW_MESSAGE("No places available")
        RETURN
    
    // Render places
    FOR EACH place IN places.places:
        placeElement = CREATE_ELEMENT("div")
        placeElement.innerHTML = `
            <h3>${place.name}</h3>
            <p>${place.description}</p>
            <div>⭐ ${place.averageRating} (${place.reviewCount} reviews)</div>
        `
        placeElement.onclick = () => selectPlace(place.id)
        ADD_TO_DOM(placeElement)

FUNCTION filterPlaces(searchTerm):
    searchTerm = searchTerm.toLowerCase()
    allPlaceElements = GET_ALL_ELEMENTS(".place-item")
    
    FOR EACH element IN allPlaceElements:
        placeText = element.textContent.toLowerCase()
        
        IF placeText.contains(searchTerm):
            SHOW_ELEMENT(element)
        ELSE:
            HIDE_ELEMENT(element)

FUNCTION selectPlace(placeId):
    // Store selected place
    APP_STATE.selectedPlaceId = placeId
    
    // Load place details
    place = GET_PLACE_BY_ID(placeId)
    UPDATE_UI_WITH_PLACE_DETAILS(place)
    
    // Load existing reviews
    loadReviewsForPlace(placeId)
    
    // Switch to feedback screen
    SHOW_SCREEN("feedbackScreen")
```

### Backend Pseudocode
```pseudocode
ENDPOINT GET /api/places/all:
    places = database.query('places')
    
    // Enhance with ratings
    FOR EACH place IN places:
        feedback = database.query('feedback', {placeId: place.id})
        
        IF feedback.length > 0:
            place.averageRating = CALCULATE_AVERAGE(feedback.rating)
            place.reviewCount = feedback.length
        ELSE:
            place.averageRating = 0
            place.reviewCount = 0
    
    RETURN {
        total: places.length,
        places: places
    }

ENDPOINT GET /api/places/search:
    query = REQUEST.query.q
    
    // Validate
    IF query is EMPTY or query.length < 2:
        RETURN ERROR(400, "Search query too short")
    
    // Search
    query_lower = query.toLowerCase()
    results = database.query('places', {
        $or: [
            {name: {$regex: query_lower}},
            {description: {$regex: query_lower}},
            {category: {$regex: query_lower}}
        ]
    })
    
    RETURN {
        total: results.length,
        query: query,
        places: results
    }
```

---

## 3. Feedback Submission

### Frontend Pseudocode
```pseudocode
FUNCTION submitFeedback(event):
    event.preventDefault()
    
    // Validate rating
    IF APP_STATE.userRating == 0:
        SHOW_ERROR("Please select a rating")
        RETURN
    
    // Get form data
    feedbackData = {
        placeId: APP_STATE.selectedPlaceId,
        rating: APP_STATE.userRating,
        reviewText: GET_VALUE("textarea#reviewText"),
        anonymous: GET_VALUE("input#anonymousCheck"),
        userId: APP_STATE.userId
    }
    
    // Sanitize
    feedbackData.reviewText = SANITIZE_TEXT(feedbackData.reviewText)
    
    // Submit to API
    response = API_CALL("POST /api/feedback/submit", feedbackData)
    
    IF response.success:
        // Show success message
        SHOW_SUCCESS_MODAL()
        
        // Reset form
        RESET_FORM()
        APP_STATE.userRating = 0
        
        // Update ratings display
        loadReviewsForPlace(APP_STATE.selectedPlaceId)
        
        // Return to place list
        DELAY(2000) {
            SHOW_SCREEN("placeScreen")
        }
    ELSE:
        SHOW_ERROR(response.error)

FUNCTION setupStarRating():
    stars = GET_ALL_ELEMENTS(".star")
    
    FOR EACH star IN stars:
        star.onclick = () => {
            rating = star.getAttribute("data-rating")
            APP_STATE.userRating = rating
            UPDATE_STAR_DISPLAY(rating)
        }
        
        star.onmouseover = () => {
            rating = star.getAttribute("data-rating")
            UPDATE_STAR_DISPLAY(rating)
        }
    
    // Reset on mouse leave
    GET_ELEMENT("#starRating").onmouseleave = () => {
        UPDATE_STAR_DISPLAY(APP_STATE.userRating)
    }

FUNCTION updateCharCount():
    text = GET_VALUE("textarea#reviewText")
    GET_ELEMENT("#charCount").textContent = text.length
```

### Backend Pseudocode
```pseudocode
ENDPOINT POST /api/feedback/submit:
    // Rate limiting
    clientIp = REQUEST.ip
    IF NOT CHECK_RATE_LIMIT(clientIp):
        RETURN ERROR(429, "Too many requests")
    
    // Get data
    data = REQUEST.body
    
    // Validate
    validation = VALIDATE_FEEDBACK(data)
    IF NOT validation.isValid:
        RETURN ERROR(400, {
            error: "Validation failed",
            details: validation.errors
        })
    
    // Sanitize
    data.reviewText = SANITIZE_TEXT(data.reviewText)
    
    // Check for duplicates
    recentFeedback = database.query('feedback', {
        placeId: data.placeId,
        ipHash: HASH_IP(clientIp),
        timestamp: {$gte: NOW - 1_HOUR}
    })
    
    IF recentFeedback.length > 0:
        RETURN ERROR(400, "You already submitted feedback recently")
    
    // Create feedback record
    feedback = {
        id: "feedback-" + CURRENT_TIMESTAMP(),
        placeId: data.placeId,
        rating: data.rating,
        reviewText: data.reviewText,
        timestamp: CURRENT_TIMESTAMP(),
        anonymous: data.anonymous,
        userId: data.anonymous ? NULL : data.userId,
        ipHash: HASH_IP(clientIp),
        flagged: false
    }
    
    // Store
    database.insert('feedback', feedback)
    
    // Invalidate cache for this place
    CACHE.delete("rating_" + data.placeId)
    
    RETURN {
        success: true,
        message: "Feedback submitted successfully",
        feedbackId: feedback.id
    }
```

---

## 4. Rating Calculation & Display

### Rating Aggregation Algorithm
```pseudocode
FUNCTION calculateRatingStats(placeId):
    // Get all feedback for place
    feedback = database.query('feedback', {placeId: placeId})
    
    IF feedback.length == 0:
        RETURN {
            averageRating: 0,
            totalReviews: 0,
            ratingDistribution: {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
        }
    
    // Calculate average
    totalRating = 0
    FOR EACH review IN feedback:
        totalRating += review.rating
    averageRating = totalRating / feedback.length
    
    // Distribution
    distribution = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
    FOR EACH review IN feedback:
        distribution[review.rating] += 1
    
    // Percentages
    percentages = {}
    FOR EACH rating, count IN distribution:
        percentages[rating] = ROUND((count / feedback.length) * 100)
    
    RETURN {
        averageRating: ROUND(averageRating, 1),
        totalReviews: feedback.length,
        ratingDistribution: distribution,
        percentages: percentages
    }

FUNCTION displayRatingBar(stats):
    HTML_OUTPUT = ""
    FOR EACH rating FROM 5 DOWN TO 1:
        count = stats.ratingDistribution[rating]
        percentage = stats.percentages[rating]
        
        HTML_OUTPUT += `
            <div class="rating-bar">
                <span>${rating} ⭐</span>
                <div class="bar" style="width: ${percentage}%"></div>
                <span>${count} (${percentage}%)</span>
            </div>
        `
    
    DISPLAY(HTML_OUTPUT)
```

### Caching Strategy
```pseudocode
FUNCTION getRatingWithCache(placeId):
    // Check cache
    cached = CACHE.get("rating_" + placeId)
    
    IF cached IS NOT NULL:
        cacheAge = NOW - cached.timestamp
        IF cacheAge < CACHE_TTL (5 minutes):
            RETURN cached.data
    
    // Not cached or expired, calculate
    stats = calculateRatingStats(placeId)
    
    // Store in cache
    CACHE.set("rating_" + placeId, {
        data: stats,
        timestamp: NOW
    })
    
    RETURN stats
```

---

## 5. Reviews Display & Sorting

### Frontend Pseudocode
```pseudocode
FUNCTION loadReviewsForPlace(placeId):
    // Fetch reviews
    response = API_CALL("GET /api/feedback/place/" + placeId)
    
    reviews = response.feedback
    
    // Sort (already done by server)
    // Additional client-side sorting
    sortOrder = GET_VALUE("select#sortOrder") || "newest"
    
    IF sortOrder == "highest":
        reviews = reviews.sort((a, b) => b.rating - a.rating)
    ELSE IF sortOrder == "lowest":
        reviews = reviews.sort((a, b) => a.rating - b.rating)
    
    // Render reviews
    reviewsContainer = GET_ELEMENT("#reviewsList")
    reviewsContainer.innerHTML = ""
    
    FOR EACH review IN reviews:
        reviewElement = CREATE_ELEMENT("div")
        reviewElement.className = "review-item"
        
        stars = "★".repeat(review.rating) + "☆".repeat(5 - review.rating)
        author = review.anonymous ? "Anonymous" : "Tourist"
        date = FORMAT_DATE(review.timestamp)
        
        reviewElement.innerHTML = `
            <div class="review-header">
                <span class="stars">${stars}</span>
                <span class="date">${date}</span>
            </div>
            ${review.reviewText ? `<p class="text">${review.reviewText}</p>` : ''}
            <p class="author">by ${author}</p>
        `
        
        ADD_TO_DOM(reviewElement, reviewsContainer)
    
    // Update summary
    stats = response.stats || calculateStats(reviews)
    DISPLAY_RATING_SUMMARY(stats)

FUNCTION sortReviews(sortBy):
    reviews = CURRENT_REVIEWS
    
    SWITCH sortBy:
        CASE "newest":
            reviews = reviews.sort((a, b) => 
                new Date(b.timestamp) - new Date(a.timestamp))
        
        CASE "oldest":
            reviews = reviews.sort((a, b) => 
                new Date(a.timestamp) - new Date(b.timestamp))
        
        CASE "highest":
            reviews = reviews.sort((a, b) => b.rating - a.rating)
        
        CASE "lowest":
            reviews = reviews.sort((a, b) => a.rating - b.rating)
        
        CASE "helpful":
            reviews = reviews.sort((a, b) => b.helpful - a.helpful)
    
    RE_RENDER_REVIEWS(reviews)
```

### Backend Pseudocode
```pseudocode
ENDPOINT GET /api/feedback/place/:placeId:
    page = REQUEST.query.page || 1
    limit = REQUEST.query.limit || 10
    sort = REQUEST.query.sort || "newest"
    
    // Validate place
    place = database.getPlace(placeId)
    IF place IS NULL:
        RETURN ERROR(404, "Place not found")
    
    // Get feedback
    feedback = database.query('feedback', {
        placeId: placeId,
        flagged: false  // Don't show flagged reviews
    })
    
    // Sort
    SWITCH sort:
        CASE "newest":
            feedback = feedback.sort((a, b) => 
                new Date(b.timestamp) - new Date(a.timestamp))
        
        CASE "highest":
            feedback = feedback.sort((a, b) => b.rating - a.rating)
        
        CASE "lowest":
            feedback = feedback.sort((a, b) => a.rating - b.rating)
    
    // Paginate
    total = feedback.length
    startIndex = (page - 1) * limit
    endIndex = startIndex + limit
    paginatedFeedback = feedback.slice(startIndex, endIndex)
    
    // Calculate stats
    stats = calculateRatingStats(placeId)
    
    RETURN {
        success: true,
        placeId: placeId,
        total: total,
        page: page,
        limit: limit,
        totalPages: CEIL(total / limit),
        stats: stats,
        feedback: paginatedFeedback
    }
```

---

## 6. Spam Detection & Rate Limiting

### Rate Limiting Algorithm
```pseudocode
FUNCTION checkRateLimit(clientIp):
    now = CURRENT_TIME()
    
    IF clientIp NOT IN requestLog:
        requestLog[clientIp] = []
    
    // Remove old requests (> 1 minute)
    requestLog[clientIp] = [
        req_time for req_time IN requestLog[clientIp]
        if now - req_time < 60_SECONDS
    ]
    
    // Check limit
    IF requestLog[clientIp].length >= MAX_REQUESTS (10):
        RETURN false  // Rate limited
    
    // Add current request
    requestLog[clientIp].append(now)
    RETURN true
```

### Duplicate Detection
```pseudocode
FUNCTION isDuplicate(placeId, ipHash, timeWindow = 3600):
    // Check for recent feedback from same IP
    recentFeedback = database.query('feedback', {
        placeId: placeId,
        ipHash: ipHash,
        timestamp: {$gte: NOW - timeWindow}
    })
    
    RETURN recentFeedback.length > 0

FUNCTION detectSpam(feedbackText):
    // Check for suspicious patterns
    
    // Repeated characters
    IF REGEX_MATCH(feedbackText, /(.)\1{5,}/):
        RETURN true
    
    // All caps
    IF feedbackText.length > 10 AND
       feedbackText.toUpperCase() == feedbackText:
        RETURN true
    
    // Excessive special characters
    specialChars = COUNT_MATCHES(feedbackText, /[!@#$%^&*]/g)
    IF specialChars / feedbackText.length > 0.3:
        RETURN true
    
    // URL detection
    IF REGEX_MATCH(feedbackText, /https?:\/\//):
        RETURN true
    
    RETURN false
```

---

## 7. Admin Dashboard Queries

### Get Dashboard Statistics
```pseudocode
FUNCTION getDashboardStats():
    totalPlaces = COUNT(database.query('places'))
    totalFeedback = COUNT(database.query('feedback'))
    totalQRCodes = COUNT(database.query('qrcodes'))
    
    // Overall average rating
    allFeedback = database.query('feedback')
    averageRating = CALCULATE_AVERAGE(allFeedback.rating)
    
    // Breakdown by place
    placeBreakdown = []
    FOR EACH place IN database.query('places'):
        placeFeedback = database.query('feedback', 
            {placeId: place.id})
        
        stats = calculateRatingStats(place.id)
        
        placeBreakdown.append({
            placeId: place.id,
            placeName: place.name,
            reviewCount: stats.totalReviews,
            averageRating: stats.averageRating
        })
    
    RETURN {
        totalPlaces: totalPlaces,
        totalFeedback: totalFeedback,
        totalQRCodes: totalQRCodes,
        averageRating: averageRating,
        placeBreakdown: placeBreakdown
    }

FUNCTION getMostReviewedPlaces(limit = 10):
    places = database.query('places')
    
    // Count feedback per place
    FOR EACH place IN places:
        feedback = database.query('feedback', 
            {placeId: place.id})
        place.reviewCount = feedback.length
    
    // Sort and limit
    sorted = places.sort((a, b) => b.reviewCount - a.reviewCount)
    RETURN sorted.slice(0, limit)

FUNCTION getReviewsNeedingModeration():
    flaggedReviews = database.query('feedback', {
        flagged: true,
        reviewed: false
    })
    
    RETURN flaggedReviews
```

---

## 8. Data Validation Functions

### Frontend Validation
```pseudocode
FUNCTION validateFeedback(feedback):
    errors = []
    
    // Rating validation
    IF feedback.rating < 1 OR feedback.rating > 5:
        errors.append("Rating must be between 1 and 5")
    
    // Review text validation
    IF feedback.reviewText:
        IF feedback.reviewText.length > 500:
            errors.append("Review cannot exceed 500 characters")
        
        IF feedback.reviewText.length < 3:
            errors.append("Review must be at least 3 characters")
    
    // Place validation
    IF NOT feedback.placeId OR feedback.placeId.empty():
        errors.append("Place ID is required")
    
    RETURN {
        isValid: errors.length == 0,
        errors: errors
    }

FUNCTION sanitizeReview(text):
    // Remove HTML tags
    text = text.replace(/<[^>]*>/g, "")
    
    // Remove dangerous characters
    text = text.replace(/[<>]/g, "")
    
    // Trim whitespace
    text = text.trim()
    
    RETURN text
```

### Backend Validation
```pseudocode
FUNCTION validateFeedbackBackend(data):
    errors = []
    
    // Place ID exists
    place = database.getPlace(data.placeId)
    IF place IS NULL:
        errors.append("Invalid place ID")
    
    // Rating is valid
    IF NOT NUMBER.isInteger(data.rating) OR 
       data.rating < 1 OR data.rating > 5:
        errors.append("Rating must be integer 1-5")
    
    // Review text length
    IF data.reviewText AND data.reviewText.length > 500:
        errors.append("Review text too long")
    
    RETURN {
        isValid: errors.length == 0,
        errors: errors
    }
```

---

## Summary Flowchart

```
User opens app
    ↓
URL contains place parameter?
    ├─ YES → Show feedback form for place
    └─ NO  → Show place list
    ↓
User searches/selects place
    ↓
Loads place details & reviews
    ↓
User submits feedback
    ↓
Validates on frontend
    ├─ INVALID → Show error
    └─ VALID   → Send to backend
    ↓
Backend validates
    ├─ INVALID → Return error
    └─ VALID   → Process feedback
    ↓
Check rate limit
    ├─ LIMITED → Return 429 error
    └─ OK      → Continue
    ↓
Check for duplicates
    ├─ DUPLICATE → Return error
    └─ NEW       → Continue
    ↓
Sanitize input
    ↓
Store in database
    ↓
Invalidate rating cache
    ↓
Return success
    ↓
Frontend shows confirmation
    ↓
Return to place list
```

---

This pseudocode provides a clear understanding of how each component works. Use it as a reference when implementing in your chosen language!
