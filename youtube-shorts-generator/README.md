# 🎬 YouTube Shorts Generator

Generate **monetizable YouTube Shorts** automatically based on your chosen niche! This tool creates professional-looking vertical videos (9:16 aspect ratio) with:

- ✅ AI-generated text-to-speech narration
- ✅ Animated captions/subtitles
- ✅ Eye-catching gradient backgrounds
- ✅ Niche-specific content templates
- ✅ Perfect format for YouTube Shorts (1080x1920)

## 🚀 Features

- **Multiple Niches**: Motivation, Facts, Finance, Health, Tech, Psychology
- **Automated Content**: Pre-written engaging scripts for each niche
- **Professional Quality**: HD video with smooth animations
- **Monetization-Ready**: Original content that meets YouTube's requirements
- **Batch Generation**: Create multiple shorts at once
- **Customizable**: Easy to add your own niches and templates

## 📋 Requirements

- Python 3.8+
- FFmpeg (for video processing)

## 🔧 Installation

1. **Install FFmpeg** (if not already installed):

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
   Download from [ffmpeg.org](https://ffmpeg.org/download.html)

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## 🎯 Usage

### List Available Niches
```bash
python main.py --list
```

### Generate a Single Short
```bash
python main.py --niche motivation
```

### Generate Multiple Shorts
```bash
python main.py --niche facts --count 5
```

### Custom Output Directory
```bash
python main.py --niche finance --count 3 --output my_videos
```

### Quick Reference
```bash
# Short form
python main.py -n health -c 3 -o output

# Long form
python main.py --niche tech --count 2 --output videos
```

## 📊 Available Niches

1. **Motivation** - Inspirational content and mindset tips
2. **Facts** - Interesting and mind-blowing facts
3. **Finance** - Money management and wealth-building tips
4. **Health** - Health hacks and wellness advice
5. **Tech** - Technology tips and tricks
6. **Psychology** - Human behavior and mind insights

## 🎨 Customization

### Adding Your Own Niche

Edit `content_templates.py` and add your niche to the `NICHE_TEMPLATES` dictionary:

```python
"your_niche": {
    "hooks": [
        "Your attention-grabbing hook...",
        "Another hook...",
    ],
    "content": [
        "Your main content here...",
        "More content...",
    ],
    "ctas": [
        "Your call-to-action...",
        "Another CTA...",
    ]
}
```

### Customizing Colors

Edit `video_generator.py` and modify the `color_schemes` dictionary:

```python
color_schemes = {
    "your_niche": [(R1, G1, B1), (R2, G2, B2)],  # RGB values
}
```

## 💰 Monetization Tips

To maximize your YouTube Shorts monetization:

1. **Consistency**: Upload 3-5 shorts per week
2. **Engagement**: Respond to comments quickly
3. **Hashtags**: Use #shorts and relevant niche hashtags
4. **Quality**: Ensure good audio quality and clear captions
5. **Originality**: All content is original and monetization-safe
6. **Duration**: Keep shorts between 15-60 seconds (optimal)
7. **Hook**: First 3 seconds are crucial - grab attention!

## 📁 Project Structure

```
youtube-shorts-generator/
├── main.py                 # Main application
├── video_generator.py      # Video creation logic
├── content_templates.py    # Content templates for each niche
├── requirements.txt        # Python dependencies
├── output/                 # Generated videos (created automatically)
├── assets/                 # Optional custom assets
└── templates/              # Optional custom templates
```

## 🎬 Video Specifications

- **Resolution**: 1080x1920 (9:16 vertical)
- **Frame Rate**: 30 FPS
- **Format**: MP4 (H.264 video, AAC audio)
- **Duration**: 15-60 seconds (varies by content)
- **Audio**: AI-generated text-to-speech
- **Captions**: Animated word-by-word subtitles

## 🐛 Troubleshooting

### FFmpeg Not Found
```bash
# Verify FFmpeg installation
ffmpeg -version

# If not installed, install it first
```

### Module Not Found
```bash
# Reinstall dependencies
pip install -r requirements.txt --upgrade
```

### Video Generation Fails
- Check available disk space
- Ensure FFmpeg is properly installed
- Try reducing the count of videos to generate

### Audio Issues
- Check internet connection (gTTS requires internet)
- Try a different language code if needed

## 🔮 Future Enhancements

- [ ] Custom background images/videos
- [ ] Multiple voice options
- [ ] Music background tracks
- [ ] Advanced text animations
- [ ] Thumbnail generation
- [ ] Direct YouTube upload
- [ ] Analytics integration
- [ ] AI-powered script generation

## 📝 License

This project is open source and available for personal and commercial use.

## ⚠️ Disclaimer

- Ensure you comply with YouTube's Terms of Service
- This tool generates original content, but you're responsible for your uploads
- Always review generated content before uploading
- Monetization depends on meeting YouTube Partner Program requirements

## 🤝 Contributing

Feel free to:
- Add new niches
- Improve video quality
- Add new features
- Report bugs
- Share your success stories!

## 📧 Support

For issues or questions:
1. Check the troubleshooting section
2. Review the examples
3. Ensure all dependencies are installed

---

**Made with ❤️ for content creators**

Start creating viral YouTube Shorts today! 🚀
