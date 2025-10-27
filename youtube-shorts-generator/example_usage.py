#!/usr/bin/env python3
"""
Example usage of the YouTube Shorts Generator
This script demonstrates how to use the generator programmatically
"""

from content_templates import get_script, get_available_niches
from video_generator import ShortsGenerator


def example_1_simple_generation():
    """Example 1: Generate a single short"""
    print("\n" + "="*60)
    print("Example 1: Generate a Single Short")
    print("="*60 + "\n")
    
    # Initialize generator
    generator = ShortsGenerator(output_dir="output")
    
    # Get a script for motivation niche
    script = get_script("motivation", index=0)
    
    # Generate the video
    output_path = generator.generate_short(
        script=script,
        output_filename="motivation_example.mp4",
        niche="motivation",
        add_title=True
    )
    
    print(f"\n✅ Video saved to: {output_path}\n")


def example_2_multiple_niches():
    """Example 2: Generate shorts for multiple niches"""
    print("\n" + "="*60)
    print("Example 2: Generate Multiple Niches")
    print("="*60 + "\n")
    
    generator = ShortsGenerator(output_dir="output")
    
    niches = ["facts", "tech", "health"]
    
    for niche in niches:
        script = get_script(niche, index=0)
        filename = f"{niche}_example.mp4"
        
        print(f"\n📹 Generating {niche} short...")
        generator.generate_short(
            script=script,
            output_filename=filename,
            niche=niche,
            add_title=True
        )


def example_3_batch_generation():
    """Example 3: Generate multiple shorts for one niche"""
    print("\n" + "="*60)
    print("Example 3: Batch Generation")
    print("="*60 + "\n")
    
    generator = ShortsGenerator(output_dir="output")
    niche = "finance"
    count = 3
    
    for i in range(count):
        script = get_script(niche, index=i)
        filename = f"{niche}_batch_{i+1}.mp4"
        
        print(f"\n📹 Generating {niche} short {i+1}/{count}...")
        generator.generate_short(
            script=script,
            output_filename=filename,
            niche=niche,
            add_title=True
        )


def example_4_list_niches():
    """Example 4: List all available niches"""
    print("\n" + "="*60)
    print("Example 4: Available Niches")
    print("="*60 + "\n")
    
    niches = get_available_niches()
    
    print("📋 Available niches:\n")
    for i, niche in enumerate(niches, 1):
        print(f"  {i}. {niche.upper()}")
        
        # Show a sample script
        sample = get_script(niche, index=0)
        preview = sample[:100] + "..." if len(sample) > 100 else sample
        print(f"     Preview: {preview}\n")


def example_5_custom_script():
    """Example 5: Use custom script (not from templates)"""
    print("\n" + "="*60)
    print("Example 5: Custom Script")
    print("="*60 + "\n")
    
    generator = ShortsGenerator(output_dir="output")
    
    # Your custom script
    custom_script = """
    Here's something amazing you need to know.
    The human brain can process images in just 13 milliseconds.
    That's faster than you can blink!
    This is why visual content is so powerful.
    Follow for more mind-blowing facts!
    """
    
    generator.generate_short(
        script=custom_script.strip(),
        output_filename="custom_script_example.mp4",
        niche="facts",
        add_title=True
    )


if __name__ == "__main__":
    print("\n🎬 YouTube Shorts Generator - Examples\n")
    print("Choose an example to run:\n")
    print("1. Generate a single short")
    print("2. Generate multiple niches")
    print("3. Batch generation (3 shorts)")
    print("4. List all available niches")
    print("5. Use custom script")
    print("0. Exit\n")
    
    choice = input("Enter your choice (0-5): ").strip()
    
    examples = {
        "1": example_1_simple_generation,
        "2": example_2_multiple_niches,
        "3": example_3_batch_generation,
        "4": example_4_list_niches,
        "5": example_5_custom_script
    }
    
    if choice in examples:
        try:
            examples[choice]()
            print("\n✅ Example completed successfully!\n")
        except Exception as e:
            print(f"\n❌ Error: {str(e)}\n")
    elif choice == "0":
        print("\n👋 Goodbye!\n")
    else:
        print("\n❌ Invalid choice\n")
