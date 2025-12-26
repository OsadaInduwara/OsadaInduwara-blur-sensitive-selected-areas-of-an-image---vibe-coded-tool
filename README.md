# Quick Blur Tool

A fast and simple Windows desktop application for blurring sensitive information in images.

## Features

✅ **Easy to Use**: Click and drag to select areas to blur  
✅ **High Quality**: No quality loss in non-blurred areas (saves with maximum quality)  
✅ **Organized Output**: Automatically saves to "blur previews" folder  
✅ **Multiple Blur Areas**: Blur as many areas as you need before saving  
✅ **Reset Function**: Undo all blurs and start over  
✅ **Large Image Support**: Scrollable canvas for handling big screenshots  

## Quick Start

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install Pillow
```

### 2. Run the Application

```bash
python quick_blur.py
```

## How to Use

1. **Open Image**: Click "📁 Open Image" and select your photo
2. **Blur Areas**: Click and drag over sensitive areas (text, faces, etc.)
3. **Repeat**: Blur as many areas as needed
4. **Save**: Click "💾 Save Image" - it will be saved in a "blur previews" folder next to your original
5. **Reset** (optional): Click "🔄 Reset All" to undo all blurs

## Creating a Standalone .exe

To create a double-clickable executable:

```bash
pip install pyinstaller
pyinstaller --onefile --noconsole --name "QuickBlur" quick_blur.py
```

The `.exe` file will be in the `dist` folder.

## Technical Details

- **Blur Strength**: Gaussian blur with radius 20 (strong enough for text redaction)
- **Quality**: JPEG saved at 100% quality, PNG saved lossless
- **Output Location**: `[original folder]/blur previews/[filename]_blurred.ext`

## Requirements

- Python 3.7+
- Pillow (PIL Fork)
- Tkinter (included with Python)

---

**Made for quick and easy sensitive information redaction on Windows PCs**
