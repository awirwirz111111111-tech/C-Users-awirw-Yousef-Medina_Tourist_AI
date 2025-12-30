# 🚀 Visual Step-by-Step Guide
## Teachable Machine + Medina Tourist AI

---

## Part 1: OVERVIEW (Read This First!)

```
YOUR TASK:
┌─────────────────────────────────────────────────────┐
│                                                       │
│  1. CREATE custom AI model on Teachable Machine     │
│     (12 classes, 1000+ images)                      │
│                                                       │
│  2. UPLOAD model to GitHub                          │
│     (get public URL)                                │
│                                                       │
│  3. UPDATE script.js                                │
│     (replace ONE URL)                               │
│                                                       │
│  4. TEST your app                                   │
│     (verify it works)                               │
│                                                       │
└─────────────────────────────────────────────────────┘

TIME: 2-3 hours total
DIFFICULTY: Easy (just follow steps!)
SUCCESS: You'll have a professional AI app
```

---

## Part 2: CREATE MODEL (1.5 hours)

### Step 1: Go to Teachable Machine

```
Open browser → Type: teachablemachine.withgoogle.com
Press Enter

OR click: https://teachablemachine.withgoogle.com/
```

### Step 2: Create New Image Project

```
You see: [Get Started] button

CLICK: [Get Started]
       ↓
SELECT: Image Project
       ↓
CHOOSE: Standard (faster, good for beginners)
       ↓
NOW: You see empty project with Class 1 and Class 2
```

### Step 3: Add 12 Classes

```
WHAT YOU HAVE:
   [Class 1] [Class 2]

WHAT YOU NEED:
   [Al-Masjid Al-Nabawi]
   [Quba Mosque]
   [Mount Uhud]
   [Bab Al-Salam Gate]
   [Medina Clock Tower]
   [Al-Baqi Cemetery]
   [Medina Old Market]
   [Salman Al-Farsi Mosque]
   [Medina Museum]
   [Medina Library]
   [Other / Unknown] ← IMPORTANT
   [Other / Unknown] ← Just the last 11
   
HOW TO DO IT:
   1. Click "Class 1" → Edit → Delete text
   2. Type: Al-Masjid Al-Nabawi
   3. Repeat for Class 2
   4. Click "Add a class" ← Add 10 more times
   5. Create all 12 classes
```

### Step 4: Collect Images

```
FOR EACH CLASS (11 landmarks):
   Get 80-100 images
   
TOTAL NEEDED: 1000+ images

WHERE TO GET:
   • Google Images: https://images.google.com
   • Unsplash: https://unsplash.com
   • Pexels: https://www.pexels.com
   • YouTube screenshots
   
FOR "Other" CLASS (must have):
   • 25+ faces (different people)
   • 25+ random buildings
   • 20+ indoor rooms
   • 15+ nature/landscape
   • 15+ random objects
   • 5+ blurry images
   TOTAL: 100+ images

SAVE ON COMPUTER:
   C:\Medina_Images\
   ├── Al-Masjid-Al-Nabawi\ (100 images)
   ├── Quba-Mosque\ (100 images)
   ├── Mount-Uhud\ (95 images)
   ... (all landmarks)
   └── Other-Unknown\ (110 images)
```

### Step 5: Upload Images to Teachable Machine

```
IN TEACHABLE MACHINE:

FOR EACH CLASS:
   1. Click class name
   2. Click "Upload" tab
   3. Click "Choose Images"
   4. Select all images from your folder
   5. Click "Open"
   6. WAIT for upload
   7. Repeat for next class

PROGRESS:
   Class 1: 100 images ✓
   Class 2: 98 images ✓
   Class 3: 95 images ✓
   ... (all 12 classes)
   
TOTAL: 1000-1100 images ✓
```

### Step 6: Train Model

```
SCROLL DOWN → FIND: "Train Model" button

CLICK: [Train]

WAIT: 5-15 minutes (console shows progress)
   Epoch 1/50...
   Epoch 2/50...
   ...
   Epoch 50/50 ✓

RESULT: 
   Accuracy: 85-92% (target: 85%+)
   
IF TOO LOW (70%):
   → Add more images
   → Retrain
```

### Step 7: Test Model

```
AFTER TRAINING:

CLICK: [Test with Webcam]

POINT CAMERA AT:
   • Al-Masjid photo → Should show high % ✓
   • Quba photo → Should show high % ✓
   • Your face → Should show "Other" 95%+ ✓
   • Random building → Should show "Other" 85%+ ✓

IF NOT WORKING:
   → Go back to Step 4
   → Collect better images
   → Retrain
```

### Step 8: Export Model

```
FIND: "Export Model" button

CLICK: [Export Model]

SELECT: "TensorFlow.js" tab

CLICK: [Download]

YOU GET: ZIP file with 3 files
   • model.json (5-10 KB)
   • weights.bin (30-60 MB)
   • metadata.json (small)

EXTRACT: These 3 files to a folder
```

---

## Part 3: UPLOAD TO GITHUB (5 minutes)

### Step 1: Create GitHub Account

```
GO TO: https://github.com

CLICK: "Sign up"

FILL IN:
   Email: [your email]
   Password: [strong password]
   Username: [something like john-ai]

VERIFY: Email

DONE: You have GitHub account ✓
```

### Step 2: Create Repository

```
LOGIN TO: GitHub

CLICK: "+" icon (top right)

SELECT: "New repository"

FILL IN:
   Repository name: medina-ai-model
   Description: Teachable Machine model for Medina
   Visibility: PUBLIC ✓

CLICK: [Create repository]

NOW: Empty repository ready ✓
```

### Step 3: Upload Model Files

```
ON GITHUB REPO PAGE:

CLICK: "Add file" → "Upload files"

DRAG & DROP (or click to select):
   ✓ model.json
   ✓ weights.bin
   ✓ metadata.json

CLICK: [Commit changes]

WAIT: Files upload (30 seconds - 2 minutes)

NOW: Files on GitHub ✓
```

### Step 4: Get Your Model URL

```
ON GITHUB REPO:

CLICK: model.json file

PAGE SHOWS: JSON content

CLICK: [Raw] button (top right)

COPY: URL from browser address bar

SHOULD LOOK LIKE:
   https://raw.githubusercontent.com/
   your-username/medina-ai-model/main/model.json

SAVE THIS: You need it next! ↓↓↓
```

---

## Part 4: UPDATE SCRIPT.JS (1 minute)

### The ONLY Change You Need to Make

```
OPEN VS CODE:
   1. Open folder: Medina_Tourist_AI
   2. Open file: script.js
   3. Press Ctrl+F (Find)
   4. Type: "const MODEL_URL"
   5. Find the line (around line 260)

YOU SEE:
   const MODEL_URL = 'https://teachablemachine.withgoogle.com/models/YOUR_MODEL_ID/model.json';

REPLACE WITH YOUR URL:
   const MODEL_URL = 'https://raw.githubusercontent.com/your-username/medina-ai-model/main/model.json';

SAVE:
   Press Ctrl+S

DONE! ✓
```

### Visual Example

```
BEFORE:
┌────────────────────────────────────────────────────┐
│ const MODEL_URL =                                  │
│   'https://teachablemachine.withgoogle.com/       │
│   models/YOUR_MODEL_ID/model.json';               │
└────────────────────────────────────────────────────┘

AFTER (Example):
┌────────────────────────────────────────────────────┐
│ const MODEL_URL =                                  │
│   'https://raw.githubusercontent.com/             │
│   john-ahmed/medina-ai-model/main/model.json';   │
└────────────────────────────────────────────────────┘

KEY CHANGES:
   ✗ Remove: teachablemachine.withgoogle.com
   ✓ Add: raw.githubusercontent.com
   ✗ Remove: /models/YOUR_MODEL_ID
   ✓ Add: /your-username/medina-ai-model/main
   ✓ Keep: /model.json at end
```

---

## Part 5: TEST YOUR APP (5 minutes)

### Step 1: Launch App

```
IN VS CODE:

1. Right-click: index.html
2. Select: "Open with Live Server"
3. Browser opens: http://localhost:5500

WAIT 15-30 SECONDS (model loading)

YOU SEE:
   ✓ "AI model ready" message
   ✓ Green dot indicator
   ✓ Camera active
```

### Step 2: Test Identification

```
CLICK: "Identify Place" button

POINT CAMERA AT:
   1. Al-Masjid photo
      Expected: "Al-Masjid Al-Nabawi" 80%+ ✓
      
   2. Quba photo
      Expected: "Quba Mosque" 80%+ ✓
      
   3. Your face
      Expected: "Unknown/Other" 90%+ ✓
      
   4. Random building
      Expected: "Unknown/Other" 85%+ ✓

IF ALL CORRECT: 🎉 SUCCESS!

IF NOT:
   → See: QUICK_REFERENCE.md → Troubleshooting
```

### Step 3: Check Features

```
VERIFY:
   ✓ Camera displays video
   ✓ "Identify Place" works
   ✓ Results show place name
   ✓ Shows confidence %
   ✓ Shows description
   ✓ Google Maps link works
   ✓ "Reset" button works
   ✓ Error messages clear

ALL GOOD? 
   Your app is ready! ✓
```

---

## Part 6: CONSOLE MESSAGES (Debugging)

### What You Should See

```
When page loads:
   ✓ Medina Tourist AI Script Loaded
   ✓ Application initialized successfully
   ✓ Camera access granted
   ✓ Custom Teachable Machine model loaded successfully
   ✓ AI model ready

When you identify a place:
   ✓ Detected: Al-Masjid Al-Nabawi (87%)
   ✓ Result displayed successfully

ERROR MESSAGES:
   ✗ "Camera permission denied" 
      → Allow camera in browser settings
   
   ✗ "Model loading failed"
      → Check MODEL_URL in script.js
      
   ✗ "Failed to analyze image"
      → Try again or refresh page
```

---

## Part 7: QUICK CHECKLIST

### Before You Start
- [ ] You have a computer with browser
- [ ] You have VS Code open
- [ ] You can access: teachablemachine.withgoogle.com
- [ ] You have internet connection

### During Model Creation
- [ ] 12 classes created
- [ ] 80-100 images per class
- [ ] 1000+ total images
- [ ] Training accuracy 85%+
- [ ] Model tested with webcam

### During GitHub Upload
- [ ] GitHub account created
- [ ] Repository created
- [ ] 3 files uploaded (model.json, weights.bin, metadata.json)
- [ ] Got public URL

### During Integration
- [ ] MODEL_URL replaced in script.js
- [ ] URL format is correct (starts with https://raw.githubusercontent...)
- [ ] URL ends with /model.json
- [ ] File saved (Ctrl+S)

### During Testing
- [ ] Model loads (15-30 seconds)
- [ ] Status shows "AI model ready"
- [ ] Identifies landmarks correctly
- [ ] "Other" class prevents false positives
- [ ] All features work

---

## Part 8: COMMON MISTAKES (Avoid These!)

```
MISTAKE 1: Wrong URL format
   ✗ https://github.com/user/repo/blob/main/model.json
   ✓ https://raw.githubusercontent.com/user/repo/main/model.json
   FIX: Click [Raw] button on GitHub

MISTAKE 2: URL doesn't end with model.json
   ✗ https://raw.githubusercontent.com/user/repo/main/
   ✓ https://raw.githubusercontent.com/user/repo/main/model.json
   FIX: Add /model.json at end

MISTAKE 3: Not enough images
   ✗ 30 images per class (too few)
   ✓ 80-100 images per class (perfect)
   FIX: Collect more images and retrain

MISTAKE 4: Missing "Other" class
   ✗ Only 11 landmark classes (weak)
   ✓ 11 landmarks + 1 "Other" (professional)
   FIX: Add "Other" with 100+ diverse images

MISTAKE 5: "Other" class too simple
   ✗ Only faces (incomplete)
   ✓ Faces, buildings, rooms, objects, landscapes (complete)
   FIX: Collect all types for "Other"

MISTAKE 6: Not testing before submitting
   ✗ Skip testing (risky)
   ✓ Test 20+ photos (professional)
   FIX: Always test thoroughly
```

---

## Part 9: WHAT IF...

### What If Model Won't Load?

```
PROBLEM: "Model loading failed" message

CHECK:
   1. Is MODEL_URL correct?
      → Copy-paste from GitHub Raw link
   
   2. Does URL end with /model.json?
      → Yes: ✓ Continue
      → No: ✗ Add /model.json
   
   3. Is URL HTTPS (not HTTP)?
      → Yes: ✓ Continue
      → No: ✗ GitHub provides HTTPS automatically
   
   4. Are all 3 files on GitHub?
      → Yes: ✓ Continue
      → No: ✗ Upload model.json, weights.bin, metadata.json
   
   5. Console errors?
      → Press F12 → Check Console tab
      → Copy error message
      → Google: "[error message] Teachable Machine"

SOLUTION: Retrace steps and check each detail
```

### What If Predictions Wrong?

```
PROBLEM: Model identifies wrong landmarks

REASON:
   • Not enough training images
   • Images not diverse enough
   • "Other" class incomplete
   • Model needs more training

SOLUTION:
   1. Go back to Teachable Machine
   2. Add 20 more images to each class
   3. Especially strengthen "Other" class
   4. Retrain model
   5. Re-export
   6. Re-upload to GitHub
   7. Update MODEL_URL if needed
   8. Test again
```

### What If Too Slow?

```
PROBLEM: Model takes forever to load

NORMAL:
   First load: 15-30 seconds (model downloads)
   After: 2-5 seconds (cached)
   
This is EXPECTED and OK!

SOLUTION:
   Just wait for "AI model ready" message
   After first time, it's fast
```

---

## Part 10: FINAL CHECKLIST BEFORE COMPETITION

```
MODEL QUALITY:
   [ ] 12 classes total
   [ ] 80-100 images per class minimum
   [ ] 1000+ total images
   [ ] Training accuracy 85%+
   [ ] "Other" class has 100+ diverse images
   [ ] Model tested and working

CODE QUALITY:
   [ ] MODEL_URL replaced in script.js
   [ ] No console errors (F12)
   [ ] Tested on multiple browsers
   [ ] Mobile camera works
   [ ] All buttons functional

APP FUNCTIONALITY:
   [ ] Camera starts automatically
   [ ] "Identify Place" works
   [ ] Landmarks identified correctly
   [ ] Confidence % displayed
   [ ] Description shown
   [ ] Google Maps link works
   [ ] "Reset" works
   [ ] Low confidence shows "Unknown"
   [ ] Error messages clear

DOCUMENTATION:
   [ ] README.md complete
   [ ] TEACHABLE_MACHINE_GUIDE.md ready
   [ ] QUICK_REFERENCE.md available
   [ ] CODE_CHANGES.md explains modifications
   [ ] Screenshots of process saved

READY TO PRESENT:
   [ ] App works reliably
   [ ] Can explain model training
   [ ] Can show training accuracy
   [ ] Can demo all features
   [ ] Can explain why "Other" class matters
```

---

## Part 11: SUCCESS INDICATORS

### You'll Know It's Working When:

```
✓ Console shows:
  "✓ Custom Teachable Machine model loaded successfully"

✓ Status bar shows:
  Green dot + "AI model ready"

✓ Predictions work:
  Al-Masjid photo → "Al-Masjid Al-Nabawi" 80%+
  Your face → "Unknown/Other" 95%+
  Random photo → "Unknown/Other" 85%+

✓ Features work:
  Place info displays
  Confidence % shown
  Google Maps link opens
  Reset clears results

✓ Everything smooth:
  No console errors
  No lag or freezing
  Mobile works too

= 🎉 PERFECT! You're ready to compete!
```

---

## SUMMARY

```
┌────────────────────────────────────────────────────┐
│  YOUR JOURNEY:                                      │
│                                                     │
│  1. ✓ Build model (Teachable Machine)             │
│  2. ✓ Upload to GitHub                            │
│  3. ✓ Update ONE URL in script.js                 │
│  4. ✓ Test thoroughly                             │
│  5. ✓ Demo to judges                              │
│  6. ✓ WIN! 🏆                                     │
│                                                     │
│  Total time: 2-3 hours                            │
│  Difficulty: EASY (just follow steps!)            │
│  Result: PROFESSIONAL AI APP ✓                    │
│                                                     │
└────────────────────────────────────────────────────┘
```

---

## 🚀 NEXT STEPS

### RIGHT NOW:
1. Open: https://teachablemachine.withgoogle.com/
2. Create new project
3. Add 12 classes
4. Start collecting images

### THEN:
1. Follow TEACHABLE_MACHINE_GUIDE.md carefully
2. Test your model thoroughly
3. Upload to GitHub
4. Update script.js
5. Test your app

### FINALLY:
1. Document everything (screenshots)
2. Prepare your demo
3. Practice your presentation
4. Compete with confidence!

**Good luck! You've got this! 🌟**

---

*Visual Step-by-Step Guide - Medina Tourist AI*  
*Updated: December 18, 2025*  
*Your Path to Success ✓*
