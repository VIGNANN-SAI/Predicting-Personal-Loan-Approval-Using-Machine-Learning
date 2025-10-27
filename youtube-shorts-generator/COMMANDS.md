# 🎮 Command Reference Guide

Quick reference for all available commands and options.

## 📋 Basic Commands

### List Available Niches
```bash
python main.py --list
python main.py -l
```

### Generate Single Short
```bash
python main.py --niche motivation
python main.py -n motivation
```

### Generate Multiple Shorts
```bash
python main.py --niche facts --count 5
python main.py -n facts -c 5
```

### Custom Output Directory
```bash
python main.py --niche tech --count 3 --output my_videos
python main.py -n tech -c 3 -o my_videos
```

### Help
```bash
python main.py --help
python main.py -h
```

---

## 🎯 Command Options

### Required Options

**--niche, -n**
- Specifies the content niche
- Required for generation
- Available: motivation, facts, finance, health, tech, psychology

```bash
python main.py -n motivation
```

### Optional Options

**--count, -c**
- Number of shorts to generate
- Default: 1
- Range: 1-100 (recommended: 1-50)

```bash
python main.py -n facts -c 10
```

**--output, -o**
- Output directory for videos
- Default: output
- Creates directory if it doesn't exist

```bash
python main.py -n health -c 5 -o videos/health
```

**--list, -l**
- Lists all available niches
- No generation occurs
- Informational only

```bash
python main.py --list
```

---

## 💡 Common Use Cases

### Daily Content Creation

**Generate 3 shorts for today:**
```bash
python main.py -n motivation -c 3
```

**Generate week's content (21 shorts):**
```bash
python main.py -n facts -c 21
```

**Generate month's content (90 shorts):**
```bash
python main.py -n finance -c 90
```

### Testing Multiple Niches

**Test all niches (5 each):**
```bash
python main.py -n motivation -c 5
python main.py -n facts -c 5
python main.py -n finance -c 5
python main.py -n health -c 5
python main.py -n tech -c 5
python main.py -n psychology -c 5
```

**Or use a loop:**
```bash
for niche in motivation facts finance health tech psychology; do
    python main.py -n $niche -c 5
done
```

### Organized Output

**Separate by niche:**
```bash
python main.py -n motivation -c 10 -o output/motivation
python main.py -n facts -c 10 -o output/facts
python main.py -n finance -c 10 -o output/finance
```

**Separate by date:**
```bash
python main.py -n tech -c 7 -o output/week1
python main.py -n tech -c 7 -o output/week2
```

**Separate by campaign:**
```bash
python main.py -n health -c 30 -o campaigns/january
python main.py -n health -c 30 -o campaigns/february
```

---

## 🔧 Advanced Usage

### Batch Processing Script

Create a file `batch_generate.sh`:
```bash
#!/bin/bash

# Generate 100 shorts across all niches
python main.py -n motivation -c 20 -o output/batch1/motivation
python main.py -n facts -c 20 -o output/batch1/facts
python main.py -n finance -c 20 -o output/batch1/finance
python main.py -n health -c 20 -o output/batch1/health
python main.py -n tech -c 10 -o output/batch1/tech
python main.py -n psychology -c 10 -o output/batch1/psychology

echo "✅ Generated 100 shorts!"
```

Make executable and run:
```bash
chmod +x batch_generate.sh
./batch_generate.sh
```

### Weekly Content Script

Create `weekly_content.sh`:
```bash
#!/bin/bash

# Get current week number
WEEK=$(date +%U)

# Generate 21 shorts (3 per day for 7 days)
python main.py -n motivation -c 21 -o output/week_$WEEK

echo "✅ Week $WEEK content ready!"
```

### Niche Testing Script

Create `test_niches.sh`:
```bash
#!/bin/bash

# Test all niches with 3 shorts each
NICHES=("motivation" "facts" "finance" "health" "tech" "psychology")

for niche in "${NICHES[@]}"; do
    echo "🎬 Generating $niche shorts..."
    python main.py -n $niche -c 3 -o output/test/$niche
done

echo "✅ All test shorts generated!"
```

---

## 📊 Output Management

### Check Generated Videos
```bash
# List all videos
ls -lh output/

# Count videos
ls output/*.mp4 | wc -l

# Check total size
du -sh output/

# Find recent videos
ls -lt output/ | head -10
```

### Organize Videos
```bash
# Create organized structure
mkdir -p output/{motivation,facts,finance,health,tech,psychology}

# Move videos by niche (if needed)
mv output/motivation_*.mp4 output/motivation/
mv output/facts_*.mp4 output/facts/
```

### Clean Up
```bash
# Remove all videos (careful!)
rm output/*.mp4

# Remove specific niche
rm output/motivation_*.mp4

# Archive old videos
mkdir -p archive/$(date +%Y-%m)
mv output/*.mp4 archive/$(date +%Y-%m)/
```

---

## 🎬 Example Workflows

### Workflow 1: Daily Upload (3 shorts/day)

**Monday morning:**
```bash
python main.py -n motivation -c 3
```

**Upload throughout the day:**
- Morning: Upload short 1
- Afternoon: Upload short 2
- Evening: Upload short 3

### Workflow 2: Weekly Batch (21 shorts/week)

**Sunday evening:**
```bash
python main.py -n facts -c 21 -o output/week_$(date +%U)
```

**Monday-Sunday:**
- Schedule 3 uploads per day in YouTube Studio

### Workflow 3: Monthly Planning (90 shorts/month)

**First day of month:**
```bash
# Generate 30 shorts for each of 3 niches
python main.py -n motivation -c 30 -o output/$(date +%B)/motivation
python main.py -n facts -c 30 -o output/$(date +%B)/facts
python main.py -n finance -c 30 -o output/$(date +%B)/finance
```

**Throughout month:**
- Upload 3 shorts daily
- Rotate between niches

### Workflow 4: Testing Phase

**Week 1:**
```bash
# Generate 5 of each niche
for niche in motivation facts finance health tech psychology; do
    python main.py -n $niche -c 5 -o output/test/$niche
done
```

**Week 2:**
- Upload all 30 shorts
- Analyze performance

**Week 3:**
```bash
# Double down on best performer (e.g., facts)
python main.py -n facts -c 20
```

---

## 🐛 Troubleshooting Commands

### Verify Installation
```bash
# Check Python
python3 --version

# Check pip
pip --version

# Check FFmpeg
ffmpeg -version

# Check installed packages
pip list | grep -E "moviepy|gtts|Pillow"
```

### Test Components
```bash
# Test content templates
python3 -c "from content_templates import get_available_niches; print(get_available_niches())"

# Test video generator import
python3 -c "from video_generator import ShortsGenerator; print('OK')"

# Test gTTS
python3 -c "from gtts import gTTS; print('gTTS OK')"
```

### Debug Mode
```bash
# Run with Python verbose mode
python3 -v main.py -n motivation

# Check for errors
python3 main.py -n motivation 2>&1 | tee error.log
```

---

## 📝 Quick Reference

### Most Common Commands

```bash
# List niches
python main.py -l

# Generate 1 short
python main.py -n motivation

# Generate 5 shorts
python main.py -n facts -c 5

# Generate 21 shorts (week's worth)
python main.py -n finance -c 21

# Custom output
python main.py -n health -c 10 -o my_videos

# Help
python main.py -h
```

### File Locations

```bash
# Main script
./main.py

# Generated videos
./output/*.mp4

# Requirements
./requirements.txt

# Documentation
./README.md
./QUICKSTART.md
./SETUP.md
```

---

## 🎯 Pro Tips

### Tip 1: Use Aliases
Add to your `.bashrc` or `.zshrc`:
```bash
alias shorts='python /path/to/youtube-shorts-generator/main.py'
alias shorts-list='shorts -l'
alias shorts-gen='shorts -n'
```

Then use:
```bash
shorts-list
shorts-gen motivation -c 5
```

### Tip 2: Create Templates
Save common commands:
```bash
# daily.sh
python main.py -n motivation -c 3

# weekly.sh
python main.py -n facts -c 21

# monthly.sh
python main.py -n finance -c 90
```

### Tip 3: Automate with Cron
```bash
# Edit crontab
crontab -e

# Generate 3 shorts every morning at 6 AM
0 6 * * * cd /path/to/youtube-shorts-generator && python main.py -n motivation -c 3
```

---

## 🚀 Getting Started

**First time? Run these commands:**

```bash
# 1. Navigate to project
cd /vercel/sandbox/youtube-shorts-generator

# 2. Install dependencies
pip install -r requirements.txt

# 3. List available niches
python main.py --list

# 4. Generate your first short
python main.py -n motivation

# 5. Check the output
ls -lh output/

# 6. Generate more!
python main.py -n facts -c 5
```

---

**Need more help? Check the documentation files!**

- `README.md` - Full documentation
- `QUICKSTART.md` - 5-minute start guide
- `SETUP.md` - Installation help
- `MONETIZATION_GUIDE.md` - Make money guide
