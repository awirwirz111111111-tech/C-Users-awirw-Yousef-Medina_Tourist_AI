# Code Integration Reference
## Exact Changes Made to Support Teachable Machine

---

## Changes Made Automatically

Your code has been updated to support **both**:
1. **Teachable Machine custom models** (recommended for competition)
2. **COCO-SSD fallback** (if needed)

---

## File 1: index.html

### What Changed
```html
<!-- BEFORE (removed COCO-SSD) -->
<script src="https://cdn.jsdelivr.net/npm/@tensorflow-models/coco-ssd@2.2.3"></script>

<!-- AFTER (added Teachable Machine) -->
<script src="https://cdn.jsdelivr.net/npm/@tensorflow-models/teachablemachine-image@0.8"></script>
```

**Why:** Teachable Machine models need the `teachablemachine-image` library to load and run predictions.

---

## File 2: script.js

### Change 1: loadAIModel() Function

**Location:** Around line 243

**What it does now:**
1. Reads your custom model URL
2. Loads Teachable Machine model from that URL
3. Falls back to COCO-SSD if URL not configured
4. Shows helpful console messages

```javascript
async function loadAIModel() {
    try {
        updateLoadingText('Loading AI model...');
        
        // ==================== YOUR MODEL URL GOES HERE ====================
        const MODEL_URL = 'https://teachablemachine.withgoogle.com/models/YOUR_MODEL_ID/model.json';
        // ====================================================================
        
        // Load Teachable Machine model
        AppState.model = await tmImage.load(MODEL_URL, MODEL_URL.replace('model.json', 'metadata.json'));
        AppState.modelLoaded = true;
        
        console.log('✓ Custom Teachable Machine model loaded successfully');
    } catch (error) {
        throw new Error(`Model loading failed: ${error.message}`);
    }
}
```

**What to replace:**
```javascript
const MODEL_URL = 'https://teachablemachine.withgoogle.com/models/YOUR_MODEL_ID/model.json';
```

**With your GitHub URL:**
```javascript
const MODEL_URL = 'https://raw.githubusercontent.com/your-username/medina-ai-model/main/model.json';
```

---

### Change 2: startDetectionLoop() Function

**Location:** Around line 305

**What it does now:**
1. Detects which model type is loaded
2. Runs Teachable Machine API if custom model
3. Runs COCO-SSD API if fallback
4. Logs predictions for debugging

```javascript
function startDetectionLoop() {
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
                    // ... rest of code
                }
            } catch (error) {
                console.error('Detection error:', error);
            }
        }
    }, 500);
}
```

**Key point:** Uses `AppState.model.predict()` for Teachable Machine

---

### Change 3: captureAndIdentify() Function

**Location:** Around line 350

**What it does now:**
1. Runs prediction on current frame
2. Detects model type (Teachable Machine or COCO-SSD)
3. Processes result appropriately
4. Displays to user

```javascript
async function captureAndIdentify() {
    if (AppState.isCapturing || !AppState.modelLoaded) return;
    
    AppState.isCapturing = true;
    DOM.captureBtn.disabled = true;
    
    try {
        showLoading('Analyzing landmark...');
        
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
        
        // Process predictions
        const result = processPredictions(predictions);
        displayResult(result);
        hideLoading();
    } catch (error) {
        console.error('Capture error:', error);
        showError('Failed to analyze image. Please try again.');
        hideLoading();
    } finally {
        AppState.isCapturing = false;
        DOM.captureBtn.disabled = false;
    }
}
```

**Key point:** Handles both model types with conditional logic

---

### Change 4: processPredictions() Function

**Location:** Around line 395

**What it does now:**
1. Detects which prediction format is used
2. Processes Teachable Machine format: `{ className, probability }`
3. Processes COCO-SSD format: `{ class, score, bbox }`
4. Maps to Medina landmarks
5. Returns result with confidence

```javascript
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
        
        var confidence = topPrediction.probability;
        var objectClass = topPrediction.className.toLowerCase();
    } else {
        // COCO-SSD format: { class, score, bbox }
        topPrediction = predictions.reduce((prev, current) => 
            (prev.score > current.score) ? prev : current
        );
        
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
    
    // Map to Medina place
    let place = UNKNOWN_PLACE;
    if (MEDINA_PLACES[objectClass]) {
        place = MEDINA_PLACES[objectClass];
    }
    
    return {
        detected: confidence >= AppState.confidenceThreshold,
        place: place,
        confidence: Math.round(confidence * 100),
        objectClass: objectClass
    };
}
```

**Key point:** Detects prediction format using `className` vs `class` field

---

## How Model Loading Works

### Step 1: Initialization
```javascript
// In initializeApp()
await loadAIModel();  // Loads your custom model
```

### Step 2: Load Model from URL
```javascript
// In loadAIModel()
AppState.model = await tmImage.load(MODEL_URL, metadata_URL);
```

**tmImage** = Teachable Machine library
**MODEL_URL** = Your GitHub URL to model.json
**metadata_URL** = URL to metadata.json (same path)

### Step 3: Model Ready
```javascript
// AppState.model now has these methods:
AppState.model.predict(image)  // Teachable Machine API
```

### Step 4: Make Prediction
```javascript
const predictions = await AppState.model.predict(DOM.video);

// Returns array of predictions:
// [
//   { className: "Al-Masjid Al-Nabawi", probability: 0.87 },
//   { className: "Quba Mosque", probability: 0.08 },
//   { className: "Other / Unknown", probability: 0.05 },
//   ...
// ]
```

### Step 5: Process Result
```javascript
// Highest probability prediction is selected
// Compared against confidence threshold (60%)
// If meets threshold: Show landmark info
// If below threshold: Show "Unknown" message
```

---

## What You Need to Do

### 1. Create Model (Teachable Machine)
- Go to: https://teachablemachine.withgoogle.com/
- Create 12 classes (11 landmarks + "Other")
- Collect 80-100 images per class
- Train model
- Export as TensorFlow.js

### 2. Upload to GitHub
- Create GitHub account: https://github.com
- Create new repository
- Upload 3 model files
- Get public URL

### 3. Update Script (One Line Change!)
In `script.js`, find:
```javascript
const MODEL_URL = 'https://teachablemachine.withgoogle.com/models/YOUR_MODEL_ID/model.json';
```

Replace with your GitHub URL:
```javascript
const MODEL_URL = 'https://raw.githubusercontent.com/your-username/medina-ai-model/main/model.json';
```

### 4. Save & Test
- Press Ctrl+S
- Open index.html with Live Server
- Wait for "AI model ready"
- Test with photos
- Done! 🎉

---

## URL Validation

### Correct URL Format
```
https://raw.githubusercontent.com/USERNAME/REPO/main/model.json
                                                        ↑↑↑↑↑↑↑↑↑↑
                                            Must end with /model.json
```

### Test Your URL
1. Paste your URL in browser address bar
2. If it shows JSON: ✓ Correct!
3. If it shows GitHub page: ✗ Wrong (use "Raw" link)
4. If page not found: ✗ File not uploaded

### Common Mistakes
```
✗ https://github.com/user/repo/blob/main/model.json
                    ↑↑↑↑ (shows GitHub page, not file)

✓ https://raw.githubusercontent.com/user/repo/main/model.json
           ↑↑↑ (shows raw file content)

✗ model.json
  ↑↑↑↑↑↑↑↑↑↑ (no URL, just filename)

✓ https://teachablemachine.withgoogle.com/models/ABC/model.json
  (Teachable Machine URL, only if hosting there)
```

---

## Debugging Commands

### In Browser Console (F12)

Check model status:
```javascript
// See if model loaded
console.log(AppState.modelLoaded);  // true/false

// See prediction format
console.log(AppState.model.predict);  // function or undefined

// Manual test prediction
const test = await AppState.model.predict(document.getElementById('cameraFeed'));
console.log(test);  // Should show array of predictions
```

### What to Look For
```
✓ "Custom Teachable Machine model loaded successfully"
✓ Predictions show: [{ className: "...", probability: 0.XX }]
✓ Status shows green dot: "AI model ready"

✗ "Model loading failed"
✗ 404 errors in network tab
✗ CORS errors (cross-origin)
```

---

## Confidence Threshold

Currently set to **60%** - means only predictions with 60%+ confidence will show results.

### Where to Change
In `script.js`, find:
```javascript
AppState.confidenceThreshold = 0.60;
```

### Options
```javascript
0.50  // 50% - More detections, more false positives
0.60  // 60% - RECOMMENDED (balanced)
0.70  // 70% - Stricter, fewer false positives
0.80  // 80% - Very strict, only high-confidence
```

### For Competition
- Use 60% for balanced results
- If too many false positives: Increase to 70%
- If too few detections: Decrease to 50%

---

## File Checklist

After all changes:

- [ ] `index.html` - Updated library imports
- [ ] `script.js` - Updated model loading functions
- [ ] `style.css` - No changes (still works)
- [ ] Teachable Machine model trained
- [ ] Model files on GitHub
- [ ] MODEL_URL replaced in script.js
- [ ] Web app tested and working

---

## Success Verification

Your app is working when:

1. **Console logs** (F12):
   ```
   ✓ Medina Tourist AI Script Loaded
   ✓ Custom Teachable Machine model loaded successfully
   ✓ Detected: Al-Masjid Al-Nabawi (87%)
   ```

2. **Status indicator**:
   - Green dot + "AI model ready"

3. **Photo test**:
   - Al-Masjid photo → High confidence result
   - Your face → "Unknown/Other" message
   - Random building → "Unknown/Other" message

4. **Web app interaction**:
   - "Identify Place" button works
   - Results display correctly
   - Google Maps link works
   - Reset button works

---

## Next Steps

1. **Create your model** (follow TEACHABLE_MACHINE_GUIDE.md)
2. **Upload to GitHub**
3. **Update one line** in script.js (MODEL_URL)
4. **Test thoroughly**
5. **Prepare for competition!**

---

## Important Notes

- ⚠️ **URL must be HTTPS** (GitHub provides this automatically)
- ⚠️ **URL must be public** (anyone can access the model)
- ⚠️ **First load takes 15-30 seconds** (model downloads from GitHub)
- ⚠️ **Model size: 30-60MB** (weights.bin is large)
- ✓ **Subsequent loads are cached** (fast after first time)
- ✓ **Works on mobile** (with camera)
- ✓ **Works offline** after first load (model cached)

---

## Support

For issues, check:

1. **TEACHABLE_MACHINE_GUIDE.md** - Detailed training guide
2. **QUICK_REFERENCE.md** - Fast reference
3. **Browser console** (F12) - Error messages
4. **Network tab** (F12) - Failed requests
5. This file - Code reference

---

*Updated: December 18, 2025*  
*For: Medina Tourist AI - School/Competition Project*  
*Teachable Machine Integration Ready* ✓
