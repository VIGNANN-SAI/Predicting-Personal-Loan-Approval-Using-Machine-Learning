"""
Video generation module for YouTube Shorts
"""

import os
import tempfile
from gtts import gTTS
from moviepy.editor import (
    VideoClip, AudioFileClip, TextClip, CompositeVideoClip,
    ColorClip, concatenate_videoclips
)
from PIL import Image, ImageDraw, ImageFont
import numpy as np


class ShortsGenerator:
    def __init__(self, output_dir="output"):
        self.output_dir = output_dir
        self.width = 1080
        self.height = 1920
        self.fps = 30
        
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
    
    def create_gradient_background(self, duration, colors=None):
        """
        Create a gradient background video
        """
        if colors is None:
            colors = [(26, 35, 126), (49, 27, 146)]  # Default purple gradient
        
        def make_frame(t):
            # Create gradient
            img = np.zeros((self.height, self.width, 3), dtype=np.uint8)
            
            # Vertical gradient
            for y in range(self.height):
                ratio = y / self.height
                color = [
                    int(colors[0][i] * (1 - ratio) + colors[1][i] * ratio)
                    for i in range(3)
                ]
                img[y, :] = color
            
            # Add subtle animation
            wave = int(20 * np.sin(t * 2))
            img = np.roll(img, wave, axis=0)
            
            return img
        
        return VideoClip(make_frame, duration=duration)
    
    def generate_audio(self, text, lang='en', slow=False):
        """
        Generate audio from text using gTTS
        """
        temp_audio = tempfile.NamedTemporaryFile(delete=False, suffix='.mp3')
        tts = gTTS(text=text, lang=lang, slow=slow)
        tts.save(temp_audio.name)
        
        audio = AudioFileClip(temp_audio.name)
        return audio, temp_audio.name
    
    def split_text_into_words(self, text, max_words_per_line=3):
        """
        Split text into chunks for animated captions
        """
        words = text.split()
        chunks = []
        
        for i in range(0, len(words), max_words_per_line):
            chunk = ' '.join(words[i:i + max_words_per_line])
            chunks.append(chunk)
        
        return chunks
    
    def create_caption_clip(self, text, start_time, duration, position='center'):
        """
        Create an animated caption clip
        """
        # Create text clip with styling
        txt_clip = TextClip(
            text,
            fontsize=70,
            color='white',
            font='Arial-Bold',
            stroke_color='black',
            stroke_width=3,
            method='caption',
            size=(self.width - 100, None),
            align='center'
        )
        
        # Position the text
        if position == 'center':
            txt_clip = txt_clip.set_position('center')
        elif position == 'bottom':
            txt_clip = txt_clip.set_position(('center', self.height - 300))
        elif position == 'top':
            txt_clip = txt_clip.set_position(('center', 200))
        
        # Set timing
        txt_clip = txt_clip.set_start(start_time).set_duration(duration)
        
        # Add fade in/out
        txt_clip = txt_clip.crossfadein(0.2).crossfadeout(0.2)
        
        return txt_clip
    
    def create_animated_captions(self, text, audio_duration):
        """
        Create animated word-by-word captions
        """
        chunks = self.split_text_into_words(text, max_words_per_line=4)
        
        # Calculate timing for each chunk
        time_per_chunk = audio_duration / len(chunks)
        
        caption_clips = []
        for i, chunk in enumerate(chunks):
            start_time = i * time_per_chunk
            clip = self.create_caption_clip(
                chunk,
                start_time,
                time_per_chunk,
                position='center'
            )
            caption_clips.append(clip)
        
        return caption_clips
    
    def add_title_card(self, title, duration=2):
        """
        Create an intro title card
        """
        # Create background
        bg = ColorClip(
            size=(self.width, self.height),
            color=(0, 0, 0),
            duration=duration
        )
        
        # Create title text
        title_clip = TextClip(
            title,
            fontsize=90,
            color='white',
            font='Arial-Bold',
            method='caption',
            size=(self.width - 100, None),
            align='center'
        ).set_position('center').set_duration(duration)
        
        # Combine
        title_card = CompositeVideoClip([bg, title_clip])
        title_card = title_card.crossfadein(0.5).crossfadeout(0.5)
        
        return title_card
    
    def generate_short(self, script, output_filename, niche="general", add_title=True):
        """
        Generate a complete YouTube Short
        """
        print(f"🎬 Generating YouTube Short: {output_filename}")
        print(f"📝 Script length: {len(script)} characters")
        
        # Generate audio
        print("🎤 Generating audio...")
        audio, temp_audio_path = self.generate_audio(script)
        audio_duration = audio.duration
        
        print(f"⏱️  Audio duration: {audio_duration:.2f} seconds")
        
        # Create background
        print("🎨 Creating background...")
        
        # Different color schemes for different niches
        color_schemes = {
            "motivation": [(255, 94, 77), (255, 145, 77)],  # Orange-red
            "facts": [(26, 35, 126), (49, 27, 146)],  # Purple
            "finance": [(17, 153, 142), (56, 239, 125)],  # Green
            "health": [(76, 175, 80), (139, 195, 74)],  # Light green
            "tech": [(33, 150, 243), (3, 169, 244)],  # Blue
            "psychology": [(156, 39, 176), (233, 30, 99)]  # Pink-purple
        }
        
        colors = color_schemes.get(niche.lower(), [(26, 35, 126), (49, 27, 146)])
        background = self.create_gradient_background(audio_duration, colors)
        
        # Create captions
        print("💬 Creating captions...")
        caption_clips = self.create_animated_captions(script, audio_duration)
        
        # Combine all elements
        print("🎞️  Compositing video...")
        video = CompositeVideoClip([background] + caption_clips)
        video = video.set_audio(audio)
        video = video.set_duration(audio_duration)
        
        # Add title card if requested
        if add_title:
            title_text = niche.upper() if niche else "WATCH THIS"
            title_card = self.add_title_card(title_text, duration=1.5)
            video = concatenate_videoclips([title_card, video], method="compose")
        
        # Export video
        output_path = os.path.join(self.output_dir, output_filename)
        print(f"💾 Exporting video to {output_path}...")
        
        video.write_videofile(
            output_path,
            fps=self.fps,
            codec='libx264',
            audio_codec='aac',
            temp_audiofile=tempfile.NamedTemporaryFile(suffix='.m4a', delete=False).name,
            remove_temp=True,
            preset='medium',
            threads=4
        )
        
        # Cleanup
        video.close()
        audio.close()
        if os.path.exists(temp_audio_path):
            os.remove(temp_audio_path)
        
        print(f"✅ Video generated successfully: {output_path}")
        print(f"📊 Final duration: {video.duration:.2f} seconds")
        
        return output_path
