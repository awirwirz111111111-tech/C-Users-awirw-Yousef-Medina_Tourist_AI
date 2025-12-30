# Quick Reference: Teachable Machine Model Integration

## 🚀 Fast Track (TL;DR)

### The 5 Steps to Success

1. **Create Model**: https://teachablemachine.withgoogle.com/
   - 12 classes (11 landmarks + 1 "Other")
   - 80-100 images per class
   - Include "Other/Unknown" class (faces, random buildings)
   - Train for accuracy 85%+

2. **Export**: Click "Export Model" → "TensorFlow.js" → "Download"
   - Get 3 files: `model.json`, `weights.bin`, `metadata.json`

3. **Upload to GitHub**:
   - Create repo: https://github.com
   - Upload 3 files
   - Get URL from `model.json` raw link
   - Example: `https://raw.githubusercontent.com/username/medina-ai-model/main/model.json`

4. **Update script.js**:
   - Find line: `const MODEL_URL = '...'`
   - Replace with your GitHub URL
   - Save file

5. **Test**:
   - Open `index.html` with Live Server
   - Wait for "AI model ready" message
   - Click "Identify Place" and test
   - Done! 🎉

---

## 📋 Recommended Landmarks (11 Classes)

```
1. Al-Masjid Al-Nabawi (Prophet's Mosque) - MOST IMPORTANT
2. Quba Mosque
3. Mount Uhud
4. Bab Al-Salam Gate
5. Medina Clock Tower
6. Al-Baqi Cemetery
7. Medina Old Market/Souk
8. Salman Al-Farsi Mosque
9. Medina Museum
10. Medina Library
11. Other / Unknown ← CRITICAL (faces, buildings, rooms)
```

---

## 📸 Image Collection Per Class

### For Each Landmark: Collect 80-100 Images

**Variety needed:**
- Multiple angles (front, side, aerial, close-up)
- Different lighting (day, evening, night)
- With people, without people
- Full view, partial view, details

**Example search terms:**
- "Al-Masjid Al-Nabawi Medina"
- "Prophet Mosque Medina"
- "Quba Mosque Medina"
- "Mount Uhud Medina"

**Where to find:**
- Google Images: https://images.google.com
- Unsplash: https://unsplash.com
- Pexels: https://www.pexels.com
- Pixabay: https://pixabay.com

### For "Other / Unknown": Collect 100+ Images

**Must include:**
- 25+ Faces (different ages, ethnicities)
- 25+ Random buildings (offices, homes, other mosques)
- 20+ Indoor rooms (bedrooms, kitchens, etc.)
- 15+ Nature/landscape (parks, streets, sky)
- 15+ Random objects (furniture, doors, windows)
- 5+ Blurry photos

---

## 🎯 Training Checklist

Before clicking "Train":

- [ ] 12 classes created
- [ ] Each class has 80-100 images
- [ ] Total: 1000-1100 images
- [ ] "Other" class has 100+ diverse images
- [ ] Images look clear and relevant
- [ ] All images different (no exact duplicates)

---

## 💾 GitHub Upload Steps

### Create Account
- Go to https://github.com → "Sign up"
- Verify email

### Create Repository
- Click **"+"** (top right) → "New repository"
- Name: `medina-ai-model`
- Make it **Public** ✓
- Click "Create repository"

### Upload Files
- Click "Add file" → "Upload files"
- Select 3 files: `model.json`, `weights.bin`, `metadata.json`
- Commit changes

### Get URL
- Click `model.json`
- Click "Raw" button
- Copy URL from address bar
- Format: `https://raw.githubusercontent.com/USERNAME/medina-ai-model/main/model.json`

---

## 🔧 Update script.js

Find this line (around line 250):
```javascript
const MODEL_URL = 'https://teachablemachine.withgoogle.com/models/YOUR_MODEL_ID/model.json';
```

Replace with your GitHub URL:
```javascript
const MODEL_URL = 'https://raw.githubusercontent.com/your-username/medina-ai-model/main/model.json';
```

Save: Ctrl+S

---

## ✅ Testing Your App

1. Open `index.html` → Live Server
2. Wait for "AI model ready" (15-30 sec)
3. Test with:
   - Al-Masjid photo → Should identify
   - Your face → Should show "Unknown"
   - Random building → Should show "Unknown"
4. Check console (F12) for errors

---

## 🐛 Quick Troubleshooting

| Problem | Solution |
|---------|----------|
| Model won't load | Check URL is correct, ends with `/model.json` |
| Wrong predictions | Add 20 more images, retrain, re-export |
| Accuracy too low (75%) | Add 50 more images per class, retrain |
| Face detected as landmark | "Other" class needs more face photos |
| URL format error | Use GitHub "Raw" link, not regular link |
| Model loads slow | Normal (15-30s first time), cached after |

---

## 📊 Quality Targets

| Metric | Minimum | Target | Excellent |
|--------|---------|--------|-----------|
| Images per class | 50 | 80-100 | 150+ |
| Total images | 600 | 1000 | 1500+ |
| Training accuracy | 75% | 85% | 92%+ |
| "Other" class images | 50 | 100 | 150+ |
| Classes | 11 | 12 | 12+ |

---

## 🎓 Best Practices for Competition

1. **Document everything**: Take screenshots of each step
2. **Show "Other" class**: Judges love seeing false negative prevention
3. **Accuracy matters**: Higher accuracy = better score
4. **Diverse images**: Different angles, lighting, seasons
5. **Clean code**: Keep comments in script.js explaining the URL
6. **Test thoroughly**: Try at least 10 different images before demo
7. **Explain your choices**: Why these 11 landmarks?
8. **Show training process**: Explain accuracy score

---

## 🔗 Important Links

- **Teachable Machine**: https://teachablemachine.withgoogle.com/
- **GitHub**: https://github.com
- **Google Images**: https://images.google.com
- **Your App Files**: `Medina_Tourist_AI/` folder
- **Script Location**: `Medina_Tourist_AI/script.js`
- **Model URL Goes Here**: Line 250 in script.js

---

## ⏱️ Time Estimate

| Task | Time |
|------|------|
| Create model & classes | 5 min |
| Collect images | 60-90 min |
| Upload to Teachable Machine | 10-15 min |
| Train model | 5-10 min |
| Test model | 5 min |
| Export model | 2 min |
| Create GitHub repo | 5 min |
| Upload to GitHub | 5 min |
| Update script.js | 2 min |
| Test web app | 10 min |
| **TOTAL** | **2-3 hours** |

---

## 🎯 Model URL Template

Save this template with YOUR info filled in:

```
GitHub Username: _________________
Repository Name: medina-ai-model
Model URL: https://raw.githubusercontent.com/[USERNAME]/medina-ai-model/main/model.json

Usage in script.js:
const MODEL_URL = 'https://raw.githubusercontent.com/[USERNAME]/medina-ai-model/main/model.json';
```

---

## ✨ Success Indicators

You'll know it's working when:

- ✓ Console shows: "Custom Teachable Machine model loaded successfully"
- ✓ Status bar shows green dot: "AI model ready"
- ✓ Al-Masjid photo → Identified as "Al-Masjid Al-Nabawi" 80%+
- ✓ Quba photo → Identified as "Quba Mosque" 80%+
- ✓ Random photo → "Unknown/Other" 85%+
- ✓ Your face → "Unknown/Other" 95%+
- ✓ Place information displays correctly
- ✓ Google Maps link works
- ✓ Reset button clears results

---

## 📞 Common Questions

**Q: How many images do I really need?**
A: Minimum 50 per class. Target 80-100. Better: 150+.

**Q: Is "Other / Unknown" really necessary?**
A: YES! It prevents false positives (faces detected as landmarks).

**Q: Can I use images from the internet?**
A: Yes, for training data. Just verify they're not copyrighted.

**Q: What if my accuracy is only 70%?**
A: Add more images (50 more per class) and retrain.

**Q: How long does the model take to load in the web app?**
A: First time: 15-30 seconds. After: 2-5 seconds (cached).

**Q: Can I test on mobile?**
A: Yes! Use your smartphone camera with the live server URL.

**Q: Do I need to pay for anything?**
A: No! Everything is free (Teachable Machine, GitHub, TensorFlow.js).

---

## 🎉 You're Ready!

Follow these steps in order, and your Medina Tourist AI app will be professional-grade and competition-ready!

**Good luck!** 🌟

---

*Last updated: December 18, 2025*
*For Medina Tourist AI - School/Competition Project*
