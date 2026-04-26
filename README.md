# 🔭 ClearLens — AI Image Denoiser
### Solution Challenge 2026 | All 6 Steps

---

## STEP 1: Problem Definition ✅

**Problem:** People capture or upload images with noise (grain, blur, distortion) reducing image quality.

**Target User:** Students, photographers, and general users who want cleaner images.

**Use Case:** User uploads a noisy image → gets a clean, enhanced version instantly.

---

## STEP 2: Scope (Core Features Only) ✅

| # | Feature           | Status |
|---|-------------------|--------|
| 1 | Image upload      | ✅     |
| 2 | Noise reduction   | ✅     |
| 3 | Output display    | ✅     |
| 4 | Download result   | ✅     |

**User Flow:**
```
User uploads image → Selects strength (Light / Medium / Heavy)
→ Clicks "Enhance Image" → Backend processes → Clean image shown → Download
```

---

## STEP 3: AI Logic ✅

**Pipeline:**
```
Input Image
   ↓
Non-local Means Denoising  ← removes grain (color-aware)
   ↓
Bilateral Filter           ← smooths while preserving edges
   ↓
Sharpening Kernel          ← restores edge clarity
   ↓
Weighted Blend (70/30)     ← balances smoothness + sharpness
   ↓
Enhanced Output Image
```

**3 Core Prompts Used:**
1. "Enhance this image by removing noise while preserving edges and details."
2. "Apply noise reduction techniques to improve clarity and sharpness."
3. "Denoise this image and return a visually clear and smooth output."

---

## STEP 4: Testing Guide ✅

### Test Inputs
| Input Type              | Expected Output              |
|-------------------------|------------------------------|
| Low-light noisy image   | Reduced grain, better detail |
| Blurry/motion-blurred   | Smoother, cleaner edges      |
| High-res noisy photo    | Preserved detail + less noise|
| Very small image (<50px)| Works — output same size     |
| Already clean image     | Minimal change (safe)        |

### Edge Cases Handled
- Already clean images → sharpening pass adds slight crispness, no degradation
- Very small images → processing still applies, no crash
- Strength settings → light/medium/heavy controls filter intensity

---

## STEP 5: Setup Instructions ✅

### Backend (Python + Flask + OpenCV)

```bash
# 1. Install dependencies
pip install flask flask-cors opencv-python numpy Pillow

# 2. Run the backend
python app.py

# Backend runs at: http://localhost:5000
```

### Frontend (HTML + JS)

```bash
# Just open index.html in your browser!
# OR serve it:
python -m http.server 8080
# Then go to: http://localhost:8080
```

### Full Stack (Both Running)
```
Terminal 1:  cd backend && python app.py
Terminal 2:  cd frontend && python -m http.server 8080
Browser:     http://localhost:8080
```

**Note:** If backend is not running, the frontend has a built-in client-side fallback that still demonstrates enhancement using Canvas API.

---

## STEP 6: Presentation ✅

### Project Title
**ClearLens — AI-Powered Image Denoiser**

### 120-Word Description
ClearLens is an AI-powered image enhancement tool that automatically removes noise, grain, and distortion from photos. Users simply upload an image, select a denoise strength (Light, Medium, or Heavy), and receive a cleaned, sharpened version in seconds.

The backend uses OpenCV's Non-local Means Denoising combined with a Bilateral Filter and a custom sharpening kernel — a pipeline that removes noise while preserving sharp edges and fine details. The frontend is a clean, responsive web interface with drag-and-drop upload, before/after preview, and a one-click download.

Built with Python, Flask, and OpenCV on the backend, and pure HTML/JavaScript on the frontend. This prototype demonstrates a complete AI-powered image processing pipeline from upload to enhanced output.

### Demo Steps (for video recording)
1. Open the app in browser
2. Drag and drop a noisy test image
3. Select strength: "Medium"
4. Click "✦ Enhance Image"
5. Show before/after comparison side by side
6. Click "Download Enhanced Image"
7. Open downloaded file to confirm quality improvement

---

## Tech Stack

| Layer    | Technology                        |
|----------|-----------------------------------|
| Backend  | Python 3, Flask, OpenCV, NumPy    |
| Frontend | HTML5, CSS3, Vanilla JavaScript   |
| AI       | OpenCV Non-local Means + Bilateral Filter |
| Hosting  | Local / Firebase Hosting          |

---

## File Structure
```
project/
├── backend/
│   ├── app.py              ← Flask API with OpenCV denoising
│   └── requirements.txt    ← Python dependencies
└── frontend/
    └── index.html          ← Complete single-file frontend
```

---

*"If it works once, it's enough. This is a prototype, not a startup."*
— Solution Challenge 2026 Guide
