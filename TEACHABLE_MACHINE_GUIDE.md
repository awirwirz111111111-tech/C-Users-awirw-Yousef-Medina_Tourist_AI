# Teachable Machine Integration Guide
## Complete Step-by-Step for Medina Tourist AI

---

## 🎯 Overview

This guide walks you through:
1. Creating a Teachable Machine model for Medina landmarks
2. Training with 80-100 images per class
3. Exporting the model
4. Uploading to GitHub
5. Connecting to your web app

**Total Time: 2-4 hours** (depending on image collection)

---

## Part 1: Teachable Machine Setup

### Step 1.1: Access Teachable Machine

1. **Open browser** and go to: https://teachablemachine.withgoogle.com/
2. Click **"Get Started"**
3. Click **"Image Project"**
4. Click **"Standard"** (faster training)

You should see a blank project with "Class 1" and "Class 2" buttons.

### Step 1.2: Rename Classes (Part 1)

You need to create 11 landmark classes + 1 "Other" class = 12 total.

**Classes to create:**
1. Al-Masjid Al-Nabawi (Prophet's Mosque)
2. Quba Mosque
3. Mount Uhud
4. Bab Al-Salam Gate
5. Medina Clock Tower
6. Al-Baqi Cemetery
7. Medina Old Market/Souk
8. Salman Al-Farsi Mosque
9. Medina Museum
10. Medina Library
11. Other / Unknown

**Steps:**
1. Click **"Class 1"** → **Edit** → Clear text → Type: **"Al-Masjid Al-Nabawi"**
2. Click **"Class 2"** → **Edit** → Clear text → Type: **"Quba Mosque"**
3. Click **"Add a class"** → Type: **"Mount Uhud"**
4. Click **"Add a class"** → Type: **"Bab Al-Salam Gate"**
5. Continue adding remaining 7 classes
6. Last class (12th): **"Other / Unknown"**

**Verify:** You should have exactly 12 class buttons visible.

---

## Part 2: Collect Training Images

### Step 2.1: Image Collection Strategy

**For each of the 11 landmark classes: Collect 80-100 images**

Total images needed: **880-1100 images**

### Step 2.2: Where to Get Images

#### **Option A: Google Images (Fastest, Free)**

For each landmark, do this:

1. Go to https://www.google.com/images
2. Search for the landmark in English
3. Example searches:
   - "Al-Masjid Al-Nabawi Medina"
   - "Prophet Mosque Medina"
   - "Quba Mosque Medina"
   - "Mount Uhud Medina"
4. Select images that show the landmark clearly
5. Right-click each image → "Save image as"
6. Save to folder: `C:\Medina_Images\[LandmarkName]\`

#### **Option B: Download from Free Stock Sites**

- **Unsplash**: https://unsplash.com (search "Medina mosque")
- **Pexels**: https://www.pexels.com (search "Islamic architecture")
- **Pixabay**: https://pixabay.com (search "mosque")
- **Wikimedia Commons**: https://commons.wikimedia.org

#### **Option C: YouTube Screenshots**

1. Find YouTube video of Medina landmark
2. Play video
3. Take screenshots at different timestamps
4. Press `Print Screen` → Paste into Paint → Save
5. Collect ~20-30 screenshots per landmark

### Step 2.3: Image Collection Checklist

For EACH landmark, collect images showing:

**Variety of Angles:**
- ✓ Front view
- ✓ Side view
- ✓ Aerial view (if available)
- ✓ Close-up details
- ✓ Distant view

**Variety of Lighting:**
- ✓ Daytime (sunny)
- ✓ Daytime (cloudy)
- ✓ Evening/sunset
- ✓ Night time (for illuminated landmarks)

**Variety of Perspectives:**
- ✓ With people in frame
- ✓ Without people
- ✓ Just the main structure
- ✓ With foreground objects
- ✓ Different seasons (if available)

**Example: For Al-Masjid Al-Nabawi (100 images)**
```
Front view (day): 15 images
Side view (day): 15 images
Aerial view: 12 images
Close-up domes: 13 images
Interior/courtyard: 12 images
Evening/night lit: 18 images
With crowds: 10 images
Detail shots: 5 images
```

### Step 2.4: Organize Files on Computer

Create folder structure:
```
C:\Medina_Images\
├── Al-Masjid-Al-Nabawi\
│   ├── 1.jpg
│   ├── 2.jpg
│   ├── 3.jpg
│   └── ... (80-100 files)
├── Quba-Mosque\
│   ├── 1.jpg
│   ├── 2.jpg
│   └── ...
├── Mount-Uhud\
├── Bab-Al-Salam-Gate\
├── Medina-Clock-Tower\
├── Al-Baqi-Cemetery\
├── Medina-Old-Market\
├── Salman-Al-Farsi-Mosque\
├── Medina-Museum\
├── Medina-Library\
└── Other-Unknown\
    ├── (faces, people, random buildings, rooms)
    └── ... (100+ files)
```

---

## Part 3: Upload Images to Teachable Machine

### Step 3.1: Upload First Landmark

1. **In Teachable Machine**, click on **"Al-Masjid Al-Nabawi"** class button
2. Click the **"Upload"** tab (should be middle option)
3. Click **"Choose Images"** or **"Add Images"**
4. Navigate to `C:\Medina_Images\Al-Masjid-Al-Nabawi\`
5. Select all images (Ctrl+A)
6. Click **"Open"**
7. **Wait for upload** (shows progress bar)

### Step 3.2: Upload Remaining Landmarks

Repeat Step 3.1 for each landmark:
- Click class name
- Click "Upload"
- Select all images from that folder
- Wait for completion

**Progress tracker:**
```
Al-Masjid Al-Nabawi: ✓ (100 images)
Quba Mosque: ✓ (95 images)
Mount Uhud: ✓ (88 images)
Bab Al-Salam Gate: ✓ (92 images)
Medina Clock Tower: ✓ (85 images)
Al-Baqi Cemetery: ✓ (90 images)
Medina Old Market: ✓ (87 images)
Salman Al-Farsi Mosque: ✓ (89 images)
Medina Museum: ✓ (83 images)
Medina Library: ✓ (86 images)
Other / Unknown: ✓ (105 images)  <-- CRITICAL
```

### Step 3.3: Upload "Other / Unknown" Class (CRITICAL!)

This is what makes your model professional.

**Images to include:**
- 25 photos of faces/people (from various sources, with permission)
- 25 photos of random buildings (offices, homes, other mosques)
- 20 photos of indoor rooms (bedrooms, kitchens, hallways)
- 15 photos of nature/landscape (parks, streets, sky)
- 15 photos of objects (furniture, doors, windows)
- 5 photos of very blurry images

**Total: 105 images for "Other"**

---

## Part 4: Train Your Model

### Step 4.1: Check Image Count

Before training, verify:

1. Scroll down to see each class
2. You should see counts like:
   ```
   Al-Masjid Al-Nabawi: 100
   Quba Mosque: 95
   ... (all 80+)
   Other / Unknown: 105
   ```

3. **Total should be 1000-1100+ images**

### Step 4.2: Start Training

1. Scroll down to **"Train Model"** section
2. Click **"Train"** button
3. **DO NOT close tab or refresh**
4. Training starts (2-10 minutes depending on image count)

**Console shows:**
```
Loading data...
Training...
Epoch 1/50
Epoch 2/50
...
Epoch 50/50
Training completed
Accuracy: 94.2%
```

### Step 4.3: Wait for Completion

- Status changes from "Training..." to "Training completed"
- Accuracy score appears (target: 85%+)
- If accuracy is 75-85%: Acceptable, try again with more images
- If accuracy is 90%+: Excellent!

---

## Part 5: Test Your Model

### Step 5.1: Real-Time Test with Webcam

1. After training completes, click **"Test with Webcam"** button
2. Allow browser permission to use camera
3. Point camera at images on your computer screen or printed photos
4. Try each landmark:
   - Show photo of Al-Masjid → Should show high % for "Al-Masjid Al-Nabawi"
   - Show photo of Quba → Should show high % for "Quba Mosque"
   - Show your face → Should show high % for "Other / Unknown"
   - Show random building → Should show high % for "Other / Unknown"

**Example output:**
```
Al-Masjid Al-Nabawi: 87% ← Correct!
Quba Mosque: 8%
Other / Unknown: 5%
```

### Step 5.2: Test Predictions

Test cases to validate:

| Scenario | Expected Result |
|----------|-----------------|
| Show Al-Masjid photo | "Al-Masjid Al-Nabawi" 80%+ |
| Show Quba photo | "Quba Mosque" 80%+ |
| Show your face | "Other / Unknown" 90%+ |
| Show random building | "Other / Unknown" 85%+ |
| Show blurry image | "Other / Unknown" 70%+ |
| Show two landmarks together | Highest % wins, ideally 80%+ |

If most tests pass: **Ready to export!**

---

## Part 6: Export Model

### Step 6.1: Export as TensorFlow.js

1. Click **"Export Model"** button
2. Select **"TensorFlow.js"** tab (should be default)
3. You should see two options:
   - **"Download"** (download as ZIP)
   - **"Upload to Cloud"** (upload directly)

### Step 6.2: Download Model Files

Click **"Download"**

A ZIP file downloads containing 3 files:
- `model.json` (main model file, ~5-10KB)
- `weights.bin` (model weights, ~30-60MB)
- `metadata.json` (class names and metadata)

**Important:** Extract these 3 files to a folder

---

## Part 7: Upload Model to GitHub (Best for Competition)

### Step 7.1: Create GitHub Account

1. Go to https://github.com
2. Click **"Sign up"**
3. Create account with:
   - Email: Your email
   - Password: Strong password
   - Username: Something like `your-name-ai-models`
4. Verify email
5. Done!

### Step 7.2: Create Repository

1. Log in to GitHub
2. Click **"+"** icon (top right) → **"New repository"**
3. Fill in:
   - **Repository name**: `medina-ai-model`
   - **Description**: "Teachable Machine model for Medina landmarks"
   - **Public**: Select this ✓
   - Click **"Create repository"**

You now have an empty repository.

### Step 7.3: Upload Model Files

1. On GitHub repository page, click **"Add file"** → **"Upload files"**
2. Select your 3 model files:
   - `model.json`
   - `weights.bin`
   - `metadata.json`
3. Scroll down → Click **"Commit changes"**

Files now upload to GitHub.

### Step 7.4: Get Your Model URL

1. Click on `model.json` file in your repository
2. Click **"Raw"** button (top right of file)
3. URL in browser address bar is your **MODEL URL**
4. Should look like:
   ```
   https://raw.githubusercontent.com/YOUR_USERNAME/medina-ai-model/main/model.json
   ```

**Copy this URL** - you'll need it in script.js

---

## Part 8: Integrate Model URL into script.js

### Step 8.1: Open script.js

1. In VS Code, open: `Medina_Tourist_AI/script.js`
2. Find this section (around line 250):

```javascript
async function loadAIModel() {
    try {
        updateLoadingText('Loading AI model...');
        
        // ==================== PASTE YOUR MODEL URL HERE ====================
        const MODEL_URL = 'https://teachablemachine.withgoogle.com/models/YOUR_MODEL_ID/model.json';
        // =====================================================================
```

### Step 8.2: Replace the Model URL

1. Copy your GitHub URL from Part 7.4
2. Replace the placeholder URL:

**BEFORE:**
```javascript
const MODEL_URL = 'https://teachablemachine.withgoogle.com/models/YOUR_MODEL_ID/model.json';
```

**AFTER (example):**
```javascript
const MODEL_URL = 'https://raw.githubusercontent.com/john-ahmed/medina-ai-model/main/model.json';
```

### Step 8.3: Save File

Press Ctrl+S to save

---

## Part 9: Test Your Web App

### Step 9.1: Launch App

1. In VS Code, right-click `index.html`
2. Select **"Open with Live Server"**
3. Browser opens at `http://localhost:5500`

### Step 9.2: Wait for Model to Load

1. **Loading text:** "Loading AI model..."
2. **Wait 15-30 seconds** (model downloads from GitHub)
3. **Status changes to:** "AI model ready" (with green dot)
4. **Console shows:** ✓ Custom Teachable Machine model loaded successfully

### Step 9.3: Test Identification

1. Click **"Identify Place"** button
2. Show a photo or point camera at:
   - Al-Masjid photo → Should identify correctly
   - Quba photo → Should identify correctly
   - Your face → Should show "Unknown/Other"
   - Random image → Should show "Unknown/Other"

**Success indicators:**
- ✓ Correct landmarks identified
- ✓ Confidence % shown
- ✓ Place information displayed
- ✓ Google Maps link works
- ✓ Low confidence shows "Unknown" card

---

## Part 10: Troubleshooting

### Issue: Model won't load

**Check:**
1. Model URL is correct (ends with `/model.json`)
2. URL is publicly accessible (test by opening in browser)
3. Browser console (F12) shows error details
4. Internet connection is stable

**Solution:**
1. Verify GitHub URL is correct
2. Make sure files are in root of GitHub repo (not in folder)
3. Try re-uploading files to GitHub
4. Clear browser cache (Ctrl+Shift+Delete)
5. Reload page

### Issue: Wrong predictions

**Possible causes:**
1. Not enough training images (need 80+ per class)
2. "Other" class missing or incomplete
3. Images not diverse enough (all same angle/lighting)
4. Model needs more training time
5. Confidence threshold too low

**Solution:**
1. Go back to Teachable Machine
2. Add 20-30 more images to low-performing classes
3. Ensure "Other" class has 100+ diverse images
4. Retrain model
5. Re-export and upload to GitHub
6. Update URL in script.js
7. Reload web app

### Issue: Model too slow

**Optimization:**
1. Model loads every time → Cached after first use
2. First use takes 15-30 seconds
3. Subsequent uses: 2-5 seconds
4. This is normal for custom models

### Issue: URL format wrong

**Correct formats:**
- ✓ `https://raw.githubusercontent.com/user/repo/main/model.json`
- ✓ `https://cdn.example.com/path/model.json`
- ✓ Upload.io link

**Wrong formats:**
- ✗ `https://github.com/user/repo/blob/main/model.json` (missing "raw")
- ✗ `https://teachablemachine.withgoogle.com/models/ABC/model.json` (Teachable Machine URL)
- ✗ Just the file name: `model.json` (must be full URL)

---

## Part 11: Competition Tips

### Quality Improvements

1. **Collect 150+ images per class** (instead of 80-100)
2. **Train for 100 epochs** (instead of 50)
3. **Test thoroughly** before submission
4. **Document your process** (take screenshots)
5. **Include "Other" class** (shows professional approach)

### Performance Optimization

1. Model loads once per session → Cached by browser
2. First prediction: ~1-2 seconds
3. Subsequent predictions: ~500ms
4. Acceptable for competition

### Presentation

1. **Show** the Teachable Machine project
2. **Explain** why you chose these 11 landmarks
3. **Demonstrate** how "Other" class prevents false positives
4. **Show accuracy** score from training
5. **Explain** image collection strategy
6. **Demo** the working web app

---

## Part 12: Quick Reference

### Model Statistics

| Metric | Target | Your Value |
|--------|--------|-----------|
| Total Classes | 12 | ___ |
| Images per Class | 80-100 | ___ |
| Total Images | 1000-1100 | ___ |
| Training Accuracy | 85%+ | ___ |
| "Other" Images | 100+ | ___ |

### Testing Checklist

- [ ] Al-Masjid identified correctly
- [ ] Quba identified correctly
- [ ] Other landmarks identified correctly
- [ ] Face → "Unknown/Other"
- [ ] Random building → "Unknown/Other"
- [ ] Confidence % displayed
- [ ] Place description shown
- [ ] Google Maps link works
- [ ] Reset button works
- [ ] Camera access works on mobile
- [ ] Model loads within 30 seconds
- [ ] Predictions work in real-time

---

## Summary

**What you've done:**
1. ✓ Created 12 image classes
2. ✓ Collected 1000+ training images
3. ✓ Trained custom model (85%+ accuracy)
4. ✓ Exported as TensorFlow.js
5. ✓ Uploaded to GitHub
6. ✓ Integrated into web app
7. ✓ Tested thoroughly

**Your app now:**
- Uses professional custom-trained AI
- Prevents false detections with "Other" class
- Identifies Medina landmarks accurately
- Works on any browser, any device
- Ready for competition

**Next steps:**
- Deploy to production
- Share on social media
- Demo to judges
- Celebrate! 🎉

---

**Need help?**
- Teachable Machine help: https://support.google.com/teachablemachine
- GitHub help: https://docs.github.com
- TensorFlow.js docs: https://js.tensorflow.org

**Questions?**
- Google the error message + "Teachable Machine"
- Check browser console (F12) for detailed errors
- Review this guide step-by-step

Good luck! Your Medina Tourist AI will be amazing! 🌟
