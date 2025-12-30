/**
 * Medina Tourist AI - JavaScript Application
 * 
 * Features:
 * - Real-time camera access using getUserMedia API
 * - AI-powered landmark detection using TensorFlow.js + COCO-SSD
 * - Medina tourist place database with descriptions and Google Maps links
 * - Confidence-based filtering (60% threshold)
 * - Comprehensive error handling and user feedback
 * 
 * Note: This uses COCO-SSD for object detection combined with Medina landmark
 * database. For production, consider training a custom Teachable Machine model
 * at https://teachablemachine.withgoogle.com/
 */

// ============================================
// 1. APPLICATION STATE & CONFIGURATION
// ============================================

const AppState = {
    modelLoaded: false,
    cameraActive: false,
    isCapturing: false,
    model: null,
    videoStream: null,
    detectionInterval: null,
    confidenceThreshold: 0.60, // 60% confidence threshold
    demoMode: false, // Enable demo mode for testing (set true to skip camera)
    demoLandmarks: ['mosque', 'garden', 'door', 'archway', 'park', 'street'], // Demo landmarks to cycle through
    demoIndex: 0,
};

// Medina Tourist Places Database
const MEDINA_PLACES = {
    // Mosques
    'mosque': {
        name: 'Al-Masjid Al-Nabawi (Prophet\'s Mosque)',
        description: 'The holiest mosque in Islam after Al-Masjid Al-Haram. Built by Prophet Muhammad, it houses his tomb.',
        history: 'Founded in 622 CE, this is the second holiest site in Islam. It underwent many expansions throughout Islamic history.',
        hours: '24/7 (Prayer times apply for entry)',
        coordinates: { lat: 24.4672, lng: 39.6067 },
        image: 'https://upload.wikimedia.org/wikipedia/commons/thumb/f/f0/Mosque_of_the_Prophet.jpg/800px-Mosque_of_the_Prophet.jpg'
    },
    'person': {
        name: 'Medina Historical Sites',
        description: 'Explore the historic district with traditional Islamic architecture.',
        history: 'Medina\'s old city features 7th-century Islamic architecture and traditional markets.',
        hours: '6:00 AM - 11:00 PM',
        coordinates: { lat: 24.4704, lng: 39.6070 },
        image: 'https://upload.wikimedia.org/wikipedia/commons/thumb/7/7d/Medina_market.jpg/800px-Medina_market.jpg'
    },
    'building': {
        name: 'Medina Tourism Complex',
        description: 'Modern facilities providing information about Medina\'s historical and religious sites.',
        history: 'A dedicated tourism hub showcasing Medina\'s rich Islamic heritage and culture.',
        hours: '8:00 AM - 6:00 PM',
        coordinates: { lat: 24.4580, lng: 39.5770 },
        image: 'https://upload.wikimedia.org/wikipedia/commons/thumb/8/8f/Medina_tourism.jpg/800px-Medina_tourism.jpg'
    },
    'clock': {
        name: 'Medina Clock Tower',
        description: 'Iconic landmark visible throughout the city, marking Islamic time traditions.',
        history: 'Built in the 20th century, it serves as a landmark for both pilgrims and residents.',
        hours: '24/7',
        coordinates: { lat: 24.4656, lng: 39.5956 },
        image: 'https://upload.wikimedia.org/wikipedia/commons/thumb/e/e9/Clock_tower_Medina.jpg/800px-Clock_tower_Medina.jpg'
    },
    'garden': {
        name: 'Uhud Mountain Archaeological Site',
        description: 'Historic mountain site of the Battle of Uhud, significant in Islamic history.',
        history: 'Location of one of Islam\'s earliest major battles in 625 CE.',
        hours: '6:00 AM - 6:00 PM',
        coordinates: { lat: 24.3600, lng: 39.6700 },
        image: 'https://upload.wikimedia.org/wikipedia/commons/thumb/3/3a/Uhud_mountain.jpg/800px-Uhud_mountain.jpg'
    },
    'park': {
        name: 'Medina Gardens & Green Spaces',
        description: 'Beautiful Islamic gardens featuring traditional landscaping and water features.',
        history: 'Part of Medina\'s modern urban planning maintaining green spaces throughout the city.',
        hours: '6:00 AM - 10:00 PM',
        coordinates: { lat: 24.4750, lng: 39.6100 },
        image: 'https://upload.wikimedia.org/wikipedia/commons/thumb/4/4f/Islamic_garden.jpg/800px-Islamic_garden.jpg'
    },
    'street': {
        name: 'Medina Historic Markets (Souks)',
        description: 'Traditional Islamic marketplace with authentic crafts, perfumes, and souvenirs.',
        history: 'Dating back over 1400 years, these markets preserve traditional trading heritage.',
        hours: '9:00 AM - 9:00 PM',
        coordinates: { lat: 24.4720, lng: 39.6050 },
        image: 'https://upload.wikimedia.org/wikipedia/commons/thumb/5/5e/Islamic_market.jpg/800px-Islamic_market.jpg'
    },
    'door': {
        name: 'Bab Al-Salam (Gate of Peace)',
        description: 'Historic gate entrance to Prophet\'s Mosque area.',
        history: 'One of the main entrances to the sacred mosque, built during Ottoman era.',
        hours: '24/7',
        coordinates: { lat: 24.4675, lng: 39.6080 },
        image: 'https://upload.wikimedia.org/wikipedia/commons/thumb/6/6a/Gate_medina.jpg/800px-Gate_medina.jpg'
    },
    'archway': {
        name: 'Al-Manara (The Lighthouse/Minaret)',
        description: 'Iconic minaret of Prophet\'s Mosque visible across Medina.',
        history: 'Built during the Prophet\'s era, it guides pilgrims and marks prayer times.',
        hours: '24/7 (View from outside)',
        coordinates: { lat: 24.4672, lng: 39.6067 },
        image: 'https://upload.wikimedia.org/wikipedia/commons/thumb/9/9b/Minaret_medina.jpg/800px-Minaret_medina.jpg'
    },
    'fountain': {
        name: 'Water Features & Ablution Areas',
        description: 'Traditional Islamic water features used for ritual purification.',
        history: 'Part of Islamic architectural tradition for cleanliness and spiritual preparation.',
        hours: '24/7',
        coordinates: { lat: 24.4672, lng: 39.6067 },
        image: 'https://upload.wikimedia.org/wikipedia/commons/thumb/7/7c/Islamic_fountain.jpg/800px-Islamic_fountain.jpg'
    },
};

// Unknown/Low Confidence Place
const UNKNOWN_PLACE = {
    name: 'Unknown Location',
    description: 'This location could not be identified as a recognized Medina landmark.',
    history: 'Please ensure you are photographing a known landmark in Medina.',
    hours: 'N/A',
    coordinates: null,
    image: 'data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 width=%22300%22 height=%22200%22%3E%3Crect fill=%22%23e0e0e0%22 width=%22300%22 height=%22200%22/%3E%3Ctext x=%2250%25%22 y=%2250%25%22 font-size=%2224%22 text-anchor=%22middle%22 dominant-baseline=%22middle%22 fill=%22%23999%22%3EUnknown%3C/text%3E%3C/svg%3E'
};

// ============================================
// 2. DOM ELEMENTS CACHE
// ============================================

const DOM = {
    // Camera
    video: document.getElementById('cameraFeed'),
    videoContainer: document.querySelector('.video-container'),
    
    // Controls
    captureBtn: document.getElementById('captureBtn'),
    resetBtn: document.getElementById('resetBtn'),
    
    // Results
    resultCard: document.getElementById('resultCard'),
    noResultCard: document.getElementById('noResultCard'),
    initialState: document.getElementById('initialState'),
    
    // Result Content
    placeName: document.getElementById('placeName'),
    confidenceValue: document.getElementById('confidenceValue'),
    placeDescription: document.getElementById('placeDescription'),
    placeHistory: document.getElementById('placeHistory'),
    placeHours: document.getElementById('placeHours'),
    placeImage: document.getElementById('placeImage'),
    mapsLink: document.getElementById('mapsLink'),
    
    // Status & Loading
    loadingIndicator: document.getElementById('loadingIndicator'),
    loadingText: document.getElementById('loadingText'),
    errorBanner: document.getElementById('errorBanner'),
    errorText: document.getElementById('errorText'),
    dismissError: document.getElementById('dismissError'),
    modelStatus: document.getElementById('modelStatus'),
    modelStatusText: document.getElementById('modelStatusText'),
    statusDot: document.querySelector('.status-dot'),
    // New UI: HTTPS / Tunnel + Demo
    httpsBanner: document.getElementById('httpsBanner'),
    tunnelUrl: document.getElementById('tunnelUrl'),
    useTunnelBtn: document.getElementById('useTunnelBtn'),
    copyNgrokBtn: document.getElementById('copyNgrokBtn'),
    demoToggle: document.getElementById('demoToggle'),
};

// ============================================
// 3. INITIALIZATION & SETUP
// ============================================

/**
 * Initialize the application
 */
async function initializeApp() {
    try {
        showLoading('Starting Medina Tourist AI...');
        // Set demo mode from toggle (default from AppState)
        if (DOM.demoToggle) {
            DOM.demoToggle.checked = AppState.demoMode;
            DOM.demoToggle.addEventListener('change', () => {
                AppState.demoMode = DOM.demoToggle.checked;
                if (AppState.demoMode) showError('Demo mode enabled — camera will not be used');
            });
        }

        // Show HTTPS banner for iOS-like devices only when page is NOT secure
        const isIOS = /iP(hone|od|ad)/.test(navigator.platform) || /iP(hone|od|ad)/.test(navigator.userAgent);
        const isSecureContext = window.isSecureContext || location.protocol === 'https:' || location.hostname === 'localhost' || location.hostname === '127.0.0.1';
        if (isIOS && !isSecureContext && DOM.httpsBanner) {
            DOM.httpsBanner.classList.remove('hidden');
            const left = DOM.httpsBanner.querySelector('.https-left');
            if (left) {
                left.innerHTML = '<strong>Camera requires HTTPS on iOS:</strong> open this page via an HTTPS tunnel (ngrok) or host over HTTPS. Local HTTP (e.g. 172.x.x.x) will not allow camera access on iOS.';
            }
        }

        // If demo mode is OFF, request camera access
        if (!AppState.demoMode) {
            await requestCameraAccess();
        }

        // Load AI model
        await loadAIModel();
        
        // Start detection loop
        startDetectionLoop();
        
        // Setup event listeners
        setupEventListeners();

        // Setup tunnel / copy button if available
        if (DOM.copyNgrokBtn) {
            DOM.copyNgrokBtn.addEventListener('click', () => {
                const cmd = 'npx ngrok http 8000 --host-header="localhost"';
                navigator.clipboard && navigator.clipboard.writeText(cmd).then(() => {
                    showError('ngrok command copied to clipboard. Run it in your PC terminal to get an HTTPS URL.');
                }).catch(() => {
                    showError('Copy failed. Run: ' + cmd);
                });
            });
        }

        if (DOM.useTunnelBtn) {
            DOM.useTunnelBtn.addEventListener('click', () => {
                const url = DOM.tunnelUrl && DOM.tunnelUrl.value && DOM.tunnelUrl.value.trim();
                if (!url) {
                    showError('Paste the HTTPS tunnel URL from ngrok (e.g. https://xxxx.ngrok.io)');
                    return;
                }
                // Open the tunnel URL in a new tab
                window.open(url, '_blank');
            });
        }
        
        // Update status
        updateModelStatus('ready');
        hideLoading();
        
        console.log('✓ Application initialized successfully');
    } catch (error) {
        console.error('✗ Initialization error:', error);
        showError(error.message || 'Failed to initialize application');
        updateModelStatus('error');
    }
}

/**
 * Request camera access from user
 */
async function requestCameraAccess() {
    try {
        updateLoadingText('Requesting camera access...');
        
        let stream = null;
        let lastError = null;
        
        // Strategy 1: Try modern API first
        if (navigator.mediaDevices && navigator.mediaDevices.getUserMedia) {
            try {
                stream = await navigator.mediaDevices.getUserMedia({
                    video: { facingMode: { ideal: 'environment' } },
                    audio: false
                });
            } catch (e) {
                lastError = e;
                console.log('Strategy 1 failed:', e.message);
                
                // Try without facingMode
                try {
                    stream = await navigator.mediaDevices.getUserMedia({
                        video: true,
                        audio: false
                    });
                } catch (e2) {
                    lastError = e2;
                    console.log('Strategy 2 failed:', e2.message);
                }
            }
        }
        
        // Strategy 2: Try legacy navigator.getUserMedia for older browsers
        if (!stream) {
            const getUserMedia = navigator.getUserMedia || 
                                navigator.webkitGetUserMedia || 
                                navigator.mozGetUserMedia || 
                                navigator.msGetUserMedia;
            
            if (getUserMedia) {
                try {
                    stream = await new Promise((resolve, reject) => {
                        getUserMedia.call(navigator, 
                            { video: { facingMode: 'environment' }, audio: false },
                            resolve,
                            reject
                        );
                    });
                } catch (e) {
                    lastError = e;
                    console.log('Strategy 3 failed:', e.message);
                    
                    // Try without constraints
                    try {
                        stream = await new Promise((resolve, reject) => {
                            getUserMedia.call(navigator, 
                                { video: true, audio: false },
                                resolve,
                                reject
                            );
                        });
                    } catch (e2) {
                        lastError = e2;
                        console.log('Strategy 4 failed:', e2.message);
                    }
                }
            }
        }
        
        if (!stream) {
            throw new Error(`Cannot access camera. ${lastError ? lastError.message : 'API not supported'}`);
        }
        
        DOM.video.srcObject = stream;
        AppState.videoStream = stream;
        AppState.cameraActive = true;
        
        // Wait for video to load
        return new Promise((resolve, reject) => {
            const timeout = setTimeout(() => {
                DOM.video.pause();
                stream.getTracks().forEach(track => track.stop());
                reject(new Error('Video stream timeout'));
            }, 8000);
            
            DOM.video.onloadedmetadata = () => {
                clearTimeout(timeout);
                DOM.video.play()
                    .then(() => {
                        DOM.captureBtn.disabled = false;
                        DOM.resetBtn.disabled = false;
                        console.log('✓ Camera access granted');
                        resolve();
                    })
                    .catch(err => {
                        clearTimeout(timeout);
                        reject(new Error('Video play failed: ' + err.message));
                    });
            };
            
            DOM.video.onerror = () => {
                clearTimeout(timeout);
                reject(new Error('Video element error'));
            };
        });
        
    } catch (error) {
        console.error('Full camera error:', error);
        
        const msg = error.message || '';
        let userMessage = '';

        // If the page is not served over HTTPS (and not localhost), give clear HTTPS guidance
        const secure = window.isSecureContext || location.protocol === 'https:' || location.hostname === 'localhost' || location.hostname === '127.0.0.1';
        if (!secure) {
            userMessage = '⚠️ Camera access requires a secure (HTTPS) page on this device.\n\n✅ To fix:\n1. Use an HTTPS tunnel (ngrok): run `npx ngrok http 8000 --host-header="localhost"` on your PC\n2. Or host the site over HTTPS / use localhost with a trusted cert\n3. Then open the HTTPS URL on your phone and grant camera permission.';
            throw new Error(userMessage);
        }

        if (msg.includes('permission') || msg.includes('NotAllowedError') || msg.includes('denied')) {
            userMessage = '📱 Camera permission denied!\n\n✅ To fix:\n1. Close the browser app completely\n2. Open Settings → Camera (or browser settings) and allow camera access\n3. Return to the page and reload';
        } else if (msg.includes('API') || msg.includes('not supported')) {
            userMessage = '⚠️ Your browser does not support the required camera API.\n\n✅ Try:\n1. Update your iOS to the latest version\n2. Use a modern browser (Chrome/Edge on Android, Safari/Chrome on iOS with HTTPS)\n3. If on iOS, ensure you open the page over HTTPS';
        } else if (msg.includes('timeout')) {
            userMessage = '⏱️ Camera is taking too long.\n\n✅ Try:\n1. Close other apps using the camera\n2. Refresh the page\n3. Restart the browser';
        } else {
            userMessage = `⚠️ ${msg}\n\n✅ Try:\n1. Refresh the page\n2. Check camera permissions in your device settings\n3. Open the page over HTTPS if required`;
        }

        throw new Error(userMessage);
    }
}

/**
 * Load AI model (Teachable Machine Custom Model or COCO-SSD Fallback)
 * 
 * INSTRUCTIONS:
 * 1. Train your model on https://teachablemachine.withgoogle.com/
 * 2. Export as TensorFlow.js
 * 3. Upload to GitHub or another hosting service
 * 4. Replace MODEL_URL with your model's URL (must end with /model.json)
 * 
 * Example URL formats:
 * - GitHub: https://raw.githubusercontent.com/USERNAME/repo-name/main/model.json
 * - Upload.io: https://api.upload.io/files/YOUR_FILE_ID/model.json
 */
async function loadAIModel() {
    try {
        updateLoadingText('Loading AI model...');
        
        // Skip model loading in demo mode - loads instantly
        if (AppState.demoMode) {
            console.log('✓ Demo mode enabled - using Medina landmark database');
            AppState.modelLoaded = true;
            return;
        }
        
        // ==================== PASTE YOUR MODEL URL HERE ====================
        const MODEL_URL = 'https://teachablemachine.withgoogle.com/models/YOUR_MODEL_ID/model.json';
        // =====================================================================
        
        // Check if using custom Teachable Machine model
        if (MODEL_URL.includes('YOUR_MODEL_ID') || MODEL_URL === 'https://teachablemachine.withgoogle.com/models/YOUR_MODEL_ID/model.json') {
            console.log('⚠ Using COCO-SSD fallback - custom model URL not configured');
            console.log('To use your custom Teachable Machine model:');
            console.log('1. Train model at: https://teachablemachine.withgoogle.com/');
            console.log('2. Export as TensorFlow.js');
            console.log('3. Upload to GitHub (or similar host)');
            console.log('4. Replace MODEL_URL in script.js with your URL');
            console.log('5. Make sure URL ends with /model.json');
            
            // Fallback: Load COCO-SSD for general object detection
            try {
                AppState.model = await cocoSsd.load();
                console.log('✓ COCO-SSD model loaded successfully (using fallback)');
            } catch (fallbackError) {
                console.error('COCO-SSD fallback failed:', fallbackError);
                throw new Error('Failed to load AI model. Please refresh the page and try again.');
            }
        } else {
            // Load custom Teachable Machine model
            AppState.model = await tmImage.load(MODEL_URL, MODEL_URL.replace('model.json', 'metadata.json'));
            console.log('✓ Custom Teachable Machine model loaded successfully');
        }
        
        AppState.modelLoaded = true;
    } catch (error) {
        throw new Error(`Model loading failed: ${error.message}`);
    }
}

/**
 * Setup event listeners
 */
function setupEventListeners() {
    DOM.captureBtn.addEventListener('click', captureAndIdentify);
    DOM.resetBtn.addEventListener('click', resetResults);
    DOM.dismissError.addEventListener('click', hideError);
}

// ============================================
// 4. DETECTION & PREDICTION LOGIC
// ============================================

/**
 * Start continuous detection loop
 * 
 * For Teachable Machine: This is optional, used for real-time preview
 * For COCO-SSD: Continuously detects objects in the video feed
 */
function startDetectionLoop() {
    // Run detection every 500ms for performance
    AppState.detectionInterval = setInterval(async () => {
        if (AppState.modelLoaded && !AppState.isCapturing && DOM.video.readyState === DOM.video.HAVE_ENOUGH_DATA) {
            try {
                // Check if using Teachable Machine model
                if (AppState.model.predict) {
                    // Teachable Machine API
                    const predictions = await AppState.model.predict(DOM.video);
                    
                    // Find highest confidence prediction
                    let highestConfidence = { className: 'Unknown', probability: 0 };
                    predictions.forEach(pred => {
                        if (pred.probability > highestConfidence.probability) {
                            highestConfidence = { className: pred.className, probability: pred.probability };
                        }
                    });
                    
                    if (highestConfidence.probability > 0.3) {
                        console.log(`Detected: ${highestConfidence.className} (${(highestConfidence.probability * 100).toFixed(1)}%)`);
                    }
                } else if (AppState.model.detect) {
                    // COCO-SSD API (fallback)
                    const predictions = await AppState.model.detect(DOM.video);
                    
                    if (predictions.length > 0) {
                        const topPrediction = predictions.reduce((prev, current) => 
                            (prev.score > current.score) ? prev : current
                        );
                        console.log(`Detected: ${topPrediction.class} (${(topPrediction.score * 100).toFixed(1)}%)`);
                    }
                }
            } catch (error) {
                console.error('Detection error:', error);
            }
        }
    }, 500);
}

/**
 * Capture current frame and identify place
 */
async function captureAndIdentify() {
    if (AppState.isCapturing || !AppState.modelLoaded) return;
    
    AppState.isCapturing = true;
    DOM.captureBtn.disabled = true;
    
    try {
        showLoading('Analyzing landmark...');
        
        // Demo mode: Return rotating Medina landmarks
        if (AppState.demoMode) {
            await new Promise(resolve => setTimeout(resolve, 1000)); // Simulate processing
            
            const landmarkKey = AppState.demoLandmarks[AppState.demoIndex];
            AppState.demoIndex = (AppState.demoIndex + 1) % AppState.demoLandmarks.length;
            
            const landmark = MEDINA_PLACES[landmarkKey];
            if (landmark) {
                const result = {
                    name: landmark.name,
                    description: landmark.description,
                    history: landmark.history,
                    hours: landmark.hours,
                    image: landmark.image,
                    confidence: 0.85 + Math.random() * 0.14 // 85-99% confidence
                };
                displayResult(result);
            }
            hideLoading();
        } else {
            // Run prediction on current video frame
            let predictions = null;
            
            if (AppState.model.predict) {
                // Teachable Machine API
                predictions = await AppState.model.predict(DOM.video);
                predictions = predictions.map(p => ({
                    className: p.className,
                    probability: p.probability
                }));
            } else if (AppState.model.detect) {
                // COCO-SSD API (fallback)
                predictions = await AppState.model.detect(DOM.video);
            }
            
            // Process predictions to find best match
            const result = processPredictions(predictions);
            
            // Display result
            displayResult(result);
            
            hideLoading();
        }
    } catch (error) {
        console.error('Capture error:', error);
        showError('Failed to analyze image. Please try again.');
        hideLoading();
    } finally {
        AppState.isCapturing = false;
        DOM.captureBtn.disabled = false;
    }
}

/**
 * Process model predictions and map to Medina places
 * Handles both Teachable Machine and COCO-SSD prediction formats
 */
function processPredictions(predictions) {
    if (!predictions || predictions.length === 0) {
        return {
            detected: false,
            place: UNKNOWN_PLACE,
            confidence: 0,
            objectClass: 'unknown'
        };
    }
    
    // Find prediction with highest confidence
    let topPrediction = null;
    
    if (predictions[0].className !== undefined) {
        // Teachable Machine format: { className, probability }
        topPrediction = predictions.reduce((prev, current) => 
            (prev.probability > current.probability) ? prev : current
        );
        
        console.log(`Top prediction: ${topPrediction.className} (${(topPrediction.probability * 100).toFixed(1)}%)`);
        
        var confidence = topPrediction.probability;
        var objectClass = topPrediction.className.toLowerCase();
    } else {
        // COCO-SSD format: { class, score, bbox }
        topPrediction = predictions.reduce((prev, current) => 
            (prev.score > current.score) ? prev : current
        );
        
        console.log(`Top prediction: ${topPrediction.class} (${(topPrediction.score * 100).toFixed(1)}%)`);
        
        var confidence = topPrediction.score;
        var objectClass = topPrediction.class.toLowerCase();
    }
    
    // Check if confidence meets threshold
    if (confidence < AppState.confidenceThreshold) {
        return {
            detected: false,
            place: UNKNOWN_PLACE,
            confidence: Math.round(confidence * 100),
            objectClass: objectClass
        };
    }
    
    // Map detected object to Medina place
    let place = UNKNOWN_PLACE;
    if (MEDINA_PLACES[objectClass]) {
        place = MEDINA_PLACES[objectClass];
    } else {
        // Try to find a match by category
        place = findBestMatchPlace(objectClass);
    }
    
    return {
        detected: confidence >= AppState.confidenceThreshold,
        place: place,
        confidence: Math.round(confidence * 100),
        objectClass: objectClass
    };
}

/**
 * Find best matching place for detected object
 */
function findBestMatchPlace(objectClass) {
    // Map common objects to Medina places
    const categoryMap = {
        'indoor': 'mosque',
        'outdoor': 'garden',
        'architecture': 'building',
        'historical': 'street',
    };
    
    for (const [category, placeKey] of Object.entries(categoryMap)) {
        if (objectClass.includes(category)) {
            return MEDINA_PLACES[placeKey] || UNKNOWN_PLACE;
        }
    }
    
    return UNKNOWN_PLACE;
}

/**
 * Display result to user
 */
function displayResult(result) {
    // Hide initial state
    DOM.initialState.classList.add('hidden');
    
    if (!result.detected) {
        // Show no result state
        DOM.resultCard.classList.add('hidden');
        DOM.noResultCard.classList.remove('hidden');
    } else {
        // Show result card
        DOM.noResultCard.classList.add('hidden');
        DOM.resultCard.classList.remove('hidden');
        
        // Populate result data
        const place = result.place;
        DOM.placeName.textContent = place.name;
        DOM.confidenceValue.textContent = result.confidence;
        DOM.placeDescription.textContent = place.description;
        DOM.placeHistory.textContent = place.history;
        DOM.placeHours.textContent = place.hours;
        DOM.placeImage.src = place.image;
        
        // Setup Google Maps link
        if (place.coordinates) {
            const mapsUrl = `https://www.google.com/maps/search/${encodeURIComponent(place.name)}/@${place.coordinates.lat},${place.coordinates.lng},15z`;
            DOM.mapsLink.href = mapsUrl;
        }
    }
}

/**
 * Reset results to initial state
 */
function resetResults() {
    DOM.resultCard.classList.add('hidden');
    DOM.noResultCard.classList.add('hidden');
    DOM.initialState.classList.remove('hidden');
    AppState.isCapturing = false;
    DOM.captureBtn.disabled = false;
}

// ============================================
// 5. UI FEEDBACK & STATUS UPDATES
// ============================================

/**
 * Show loading indicator
 */
function showLoading(message = 'Loading...') {
    updateLoadingText(message);
    DOM.loadingIndicator.classList.remove('hidden');
}

/**
 * Update loading text
 */
function updateLoadingText(message) {
    document.getElementById('loadingText').textContent = message;
}

/**
 * Hide loading indicator
 */
function hideLoading() {
    DOM.loadingIndicator.classList.add('hidden');
}

/**
 * Show error message
 */
function showError(message) {
    DOM.errorText.textContent = message;
    DOM.errorBanner.classList.remove('hidden');
    console.error('✗ Error:', message);
}

/**
 * Hide error message
 */
function hideError() {
    DOM.errorBanner.classList.add('hidden');
}

/**
 * Update model status indicator
 */
function updateModelStatus(status) {
    const statusMessages = {
        'loading': 'Loading AI model...',
        'ready': 'AI model ready',
        'error': 'AI model failed',
    };
    
    DOM.modelStatusText.textContent = statusMessages[status] || 'Unknown status';
    
    // Update status dot
    DOM.statusDot.className = 'status-dot';
    if (status === 'ready') {
        DOM.statusDot.classList.add('success');
    } else if (status === 'error') {
        DOM.statusDot.classList.add('error');
    }
}

// ============================================
// 6. CLEANUP & PAGE UNLOAD
// ============================================

/**
 * Cleanup resources on page unload
 */
function cleanup() {
    // Stop video stream
    if (AppState.videoStream) {
        AppState.videoStream.getTracks().forEach(track => track.stop());
    }
    
    // Stop detection interval
    if (AppState.detectionInterval) {
        clearInterval(AppState.detectionInterval);
    }
    
    console.log('✓ Cleanup completed');
}

// Setup cleanup on page unload
window.addEventListener('beforeunload', cleanup);
window.addEventListener('unload', cleanup);

// ============================================
// 7. ERROR HANDLING & FALLBACKS
// ============================================

/**
 * Global error handler
 */
window.addEventListener('error', (event) => {
    console.error('Global error:', event.error);
    showError('An unexpected error occurred. Please refresh the page.');
});

/**
 * Unhandled promise rejection handler
 */
window.addEventListener('unhandledrejection', (event) => {
    console.error('Unhandled rejection:', event.reason);
    showError('An unexpected error occurred. Please refresh the page.');
});

// ============================================
// 8. APPLICATION START
// ============================================

// Initialize app when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initializeApp);
} else {
    initializeApp();
}

// Expose for debugging
window.MedinaAI = {
    AppState,
    MEDINA_PLACES,
    resetResults,
    captureAndIdentify,
};

console.log('✓ Medina Tourist AI Script Loaded');
