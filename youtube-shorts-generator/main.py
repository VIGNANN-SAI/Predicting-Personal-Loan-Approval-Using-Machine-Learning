#!/usr/bin/env python3
"""
YouTube Shorts Generator - Main Application
Generate monetizable YouTube Shorts based on your niche
"""

import argparse
import sys
from datetime import datetime
from content_templates import get_script, get_available_niches
from video_generator import ShortsGenerator


def print_banner():
    """Print application banner"""
    banner = """
    ╔═══════════════════════════════════════════════════════╗
    ║                                                       ║
    ║        🎬 YOUTUBE SHORTS GENERATOR 🎬                ║
    ║                                                       ║
    ║     Create Monetizable Shorts in Minutes!            ║
    ║                                                       ║
    ╚═══════════════════════════════════════════════════════╝
    """
    print(banner)


def list_niches():
    """Display available niches"""
    niches = get_available_niches()
    print("\n📋 Available Niches:\n")
    for i, niche in enumerate(niches, 1):
        print(f"  {i}. {niche.upper()}")
    print()


def generate_shorts(niche, count=1, output_dir="output"):
    """
    Generate YouTube Shorts for a given niche
    
    Args:
        niche: The content niche
        count: Number of shorts to generate
        output_dir: Output directory for videos
    """
    print(f"\n🎯 Niche: {niche.upper()}")
    print(f"📹 Generating {count} short(s)...\n")
    
    generator = ShortsGenerator(output_dir=output_dir)
    generated_files = []
    
    for i in range(count):
        try:
            # Get script for this niche
            script = get_script(niche, index=i)
            
            # Generate filename with timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{niche}_{timestamp}_{i+1}.mp4"
            
            print(f"\n{'='*60}")
            print(f"📹 Generating Short {i+1}/{count}")
            print(f"{'='*60}\n")
            
            # Generate the video
            output_path = generator.generate_short(
                script=script,
                output_filename=filename,
                niche=niche,
                add_title=True
            )
            
            generated_files.append(output_path)
            print(f"\n✅ Short {i+1} completed!\n")
            
        except Exception as e:
            print(f"\n❌ Error generating short {i+1}: {str(e)}\n")
            continue
    
    return generated_files


def main():
    """Main application entry point"""
    parser = argparse.ArgumentParser(
        description="Generate monetizable YouTube Shorts based on your niche",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --niche motivation --count 3
  python main.py --list
  python main.py -n facts -c 5 -o my_videos
        """
    )
    
    parser.add_argument(
        '-n', '--niche',
        type=str,
        help='Content niche (e.g., motivation, facts, finance)'
    )
    
    parser.add_argument(
        '-c', '--count',
        type=int,
        default=1,
        help='Number of shorts to generate (default: 1)'
    )
    
    parser.add_argument(
        '-o', '--output',
        type=str,
        default='output',
        help='Output directory (default: output)'
    )
    
    parser.add_argument(
        '-l', '--list',
        action='store_true',
        help='List available niches'
    )
    
    args = parser.parse_args()
    
    print_banner()
    
    # List niches if requested
    if args.list:
        list_niches()
        return
    
    # Validate niche is provided
    if not args.niche:
        print("❌ Error: Please provide a niche using --niche or -n")
        print("\nUse --list to see available niches")
        print("Example: python main.py --niche motivation --count 3\n")
        sys.exit(1)
    
    # Validate niche exists
    available_niches = get_available_niches()
    if args.niche.lower() not in available_niches:
        print(f"❌ Error: Niche '{args.niche}' not found")
        print("\n📋 Available niches:")
        for niche in available_niches:
            print(f"  • {niche}")
        print()
        sys.exit(1)
    
    # Generate shorts
    try:
        generated_files = generate_shorts(
            niche=args.niche.lower(),
            count=args.count,
            output_dir=args.output
        )
        
        # Summary
        print("\n" + "="*60)
        print("🎉 GENERATION COMPLETE!")
        print("="*60)
        print(f"\n✅ Successfully generated {len(generated_files)} short(s)")
        print(f"📁 Output directory: {args.output}\n")
        
        print("📹 Generated files:")
        for i, file_path in enumerate(generated_files, 1):
            print(f"  {i}. {file_path}")
        
        print("\n💡 Tips for YouTube Monetization:")
        print("  • Upload consistently (3-5 shorts per week)")
        print("  • Use relevant hashtags (#shorts #viral)")
        print("  • Create eye-catching thumbnails")
        print("  • Engage with comments")
        print("  • Keep content original and valuable")
        print("\n🚀 Ready to upload to YouTube!\n")
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Generation cancelled by user\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {str(e)}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
