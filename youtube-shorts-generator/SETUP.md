# 🔧 Complete Setup Guide

## Prerequisites

Before you begin, ensure you have:
- Python 3.8 or higher
- pip (Python package manager)
- FFmpeg (video processing library)
- Internet connection (for text-to-speech)

## Installation Steps

### 1. Verify Python Installation

```bash
python3 --version
# Should show Python 3.8 or higher
```

If Python is not installed:
- **Ubuntu/Debian**: `sudo apt install python3 python3-pip`
- **macOS**: `brew install python3`
- **Windows**: Download from [python.org](https://www.python.org/downloads/)

### 2. Install FFmpeg

FFmpeg is required for video processing.

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install ffmpeg
```

**macOS:**
```bash
brew install ffmpeg
```

**Windows:**
1. Download from [ffmpeg.org](https://ffmpeg.org/download.html)
2. Extract to `C:\ffmpeg`
3. Add `C:\ffmpeg\bin` to PATH

**Verify installation:**
```bash
ffmpeg -version
```

### 3. Install Python Dependencies

Navigate to the project directory and install required packages:

```bash
cd youtube-shorts-generator
pip install -r requirements.txt
```

Or install individually:
```bash
pip install moviepy==1.0.3
pip install gtts==2.5.1
pip install Pillow==10.3.0
pip install numpy==1.26.4
pip install pydub==0.25.1
pip install requests==2.31.0
```

### 4. Verify Installation

Test that everything is working:

```bash
python main.py --list
```

You should see a list of available niches.

## Common Installation Issues

### Issue: "FFmpeg not found"

**Solution:**
```bash
# Check if FFmpeg is installed
which ffmpeg

# If not found, install it
sudo apt install ffmpeg  # Linux
brew install ffmpeg      # macOS
```

### Issue: "No module named 'moviepy'"

**Solution:**
```bash
pip install moviepy --upgrade
```

### Issue: "Permission denied"

**Solution:**
```bash
# Make scripts executable
chmod +x main.py

# Or use python3 directly
python3 main.py --list
```

### Issue: "ImageMagick not found" (MoviePy warning)

**Solution:**
```bash
# Ubuntu/Debian
sudo apt install imagemagick

# macOS
brew install imagemagick
```

Then configure MoviePy:
```bash
# Find ImageMagick path
which convert

# Edit MoviePy config (if needed)
# Usually auto-detected
```

### Issue: "gTTS connection error"

**Solution:**
- Check internet connection
- gTTS requires internet to generate speech
- Try again or check firewall settings

### Issue: "Memory error" during video generation

**Solution:**
- Close other applications
- Generate fewer videos at once
- Reduce video quality in `video_generator.py`

## Virtual Environment (Recommended)

Using a virtual environment keeps dependencies isolated:

```bash
# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# When done, deactivate
deactivate
```

## Testing Your Installation

### Test 1: List Niches
```bash
python main.py --list
```
Expected: List of 6 niches displayed

### Test 2: Generate a Short
```bash
python main.py --niche motivation
```
Expected: Video file created in `output/` folder

### Test 3: Check Video
```bash
ls -lh output/
```
Expected: MP4 file with size > 1MB

### Test 4: Play Video
```bash
# Linux
vlc output/*.mp4

# macOS
open output/*.mp4

# Windows
start output/*.mp4
```

## System Requirements

### Minimum:
- CPU: Dual-core 2.0 GHz
- RAM: 4 GB
- Storage: 1 GB free space
- Internet: Required for text-to-speech

### Recommended:
- CPU: Quad-core 2.5 GHz+
- RAM: 8 GB+
- Storage: 5 GB+ free space
- Internet: Stable broadband connection

## Performance Tips

1. **Faster Generation:**
   - Use SSD storage
   - Close unnecessary applications
   - Generate videos one at a time initially

2. **Better Quality:**
   - Ensure stable internet for TTS
   - Use recommended Python versions
   - Keep FFmpeg updated

3. **Batch Processing:**
   - Generate during off-hours
   - Use `--count` for multiple videos
   - Monitor system resources

## Troubleshooting Commands

```bash
# Check Python version
python3 --version

# Check pip version
pip --version

# Check FFmpeg
ffmpeg -version

# List installed packages
pip list

# Check MoviePy
python3 -c "import moviepy; print(moviepy.__version__)"

# Check gTTS
python3 -c "from gtts import gTTS; print('gTTS OK')"

# Test video codec
ffmpeg -codecs | grep h264
```

## Getting Help

If you encounter issues:

1. Check error messages carefully
2. Verify all dependencies are installed
3. Try the troubleshooting commands above
4. Check system requirements
5. Review the README.md for examples

## Next Steps

Once setup is complete:

1. Read [QUICKSTART.md](QUICKSTART.md) for usage guide
2. Try [example_usage.py](example_usage.py) for code examples
3. Generate your first batch of shorts
4. Upload to YouTube and start growing!

---

**Setup complete? Start creating!** 🚀

```bash
python main.py --niche motivation --count 5
```
