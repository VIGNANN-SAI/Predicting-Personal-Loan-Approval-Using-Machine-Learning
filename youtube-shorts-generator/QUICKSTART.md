# 🚀 Quick Start Guide

Get your first YouTube Short generated in 5 minutes!

## Step 1: Install Dependencies

```bash
# Install Python packages
pip install -r requirements.txt

# Install FFmpeg (if not already installed)
# Ubuntu/Debian:
sudo apt update && sudo apt install ffmpeg

# macOS:
brew install ffmpeg
```

## Step 2: List Available Niches

```bash
python main.py --list
```

You'll see:
- motivation
- facts
- finance
- health
- tech
- psychology

## Step 3: Generate Your First Short

```bash
python main.py --niche motivation
```

That's it! Your video will be in the `output/` folder.

## Step 4: Generate Multiple Shorts

```bash
# Generate 5 shorts about facts
python main.py --niche facts --count 5

# Generate 3 shorts about finance
python main.py -n finance -c 3
```

## 📹 What You Get

Each generated short includes:
- ✅ Professional voiceover (text-to-speech)
- ✅ Animated captions
- ✅ Eye-catching gradient background
- ✅ Perfect 9:16 vertical format
- ✅ 15-60 seconds duration
- ✅ Ready to upload to YouTube

## 💡 Pro Tips

1. **Batch Generate**: Create 5-10 shorts at once for the week
   ```bash
   python main.py -n motivation -c 10
   ```

2. **Mix Niches**: Generate different content types
   ```bash
   python main.py -n facts -c 3
   python main.py -n health -c 3
   python main.py -n tech -c 3
   ```

3. **Custom Output**: Organize by date or niche
   ```bash
   python main.py -n finance -c 5 -o output/finance_week1
   ```

## 🎯 Upload to YouTube

1. Go to YouTube Studio
2. Click "Create" → "Upload videos"
3. Select your generated MP4 file
4. Add title: "[Niche] + Hook from video"
5. Add description with relevant keywords
6. Add hashtags: #shorts #[yourniche] #viral
7. Set visibility to Public
8. Click "Publish"

## 📊 Monetization Checklist

- [ ] Join YouTube Partner Program (1,000 subscribers + 4,000 watch hours)
- [ ] Upload consistently (3-5 shorts per week)
- [ ] Engage with comments
- [ ] Use trending hashtags
- [ ] Create compelling thumbnails
- [ ] Keep content original and valuable

## 🔥 Content Strategy

**Week 1-2**: Test different niches
```bash
python main.py -n motivation -c 5
python main.py -n facts -c 5
python main.py -n finance -c 5
```

**Week 3-4**: Double down on what works
- Check analytics
- Generate more of top-performing niche
- Experiment with posting times

**Month 2+**: Scale up
- Generate 20-30 shorts per week
- Schedule uploads
- Build audience

## ⚡ Common Commands

```bash
# List niches
python main.py --list

# Generate 1 short
python main.py -n motivation

# Generate 5 shorts
python main.py -n facts -c 5

# Custom output folder
python main.py -n tech -c 3 -o my_videos

# See all options
python main.py --help
```

## 🐛 Troubleshooting

**"FFmpeg not found"**
```bash
# Install FFmpeg first
sudo apt install ffmpeg  # Linux
brew install ffmpeg      # macOS
```

**"Module not found"**
```bash
pip install -r requirements.txt
```

**"Permission denied"**
```bash
chmod +x main.py
```

## 🎬 Next Steps

1. Generate your first batch of shorts
2. Upload to YouTube
3. Monitor performance
4. Iterate and improve
5. Scale up production

---

**Ready to go viral? Start generating now!** 🚀

```bash
python main.py -n motivation -c 5
```
