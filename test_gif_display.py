#!/usr/bin/env python3
"""
Quick test script to verify GIF loading and display
"""

import cv2
import time
from main import load_reference_images, show_reference_image, GifPlayer

def test_gif_display():
    """Test GIF and image display"""
    print("=" * 60)
    print("GIF DISPLAY TEST")
    print("=" * 60)
    
    # Load all reference images/GIFs
    print("\nLoading media files...")
    reference_images = load_reference_images()
    
    if not reference_images:
        print("❌ No media files loaded!")
        return
    
    print(f"\n✓ Loaded {len(reference_images)} media files")
    
    # Create window
    window_name = "GIF Test - Press 'q' to quit"
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.resizeWindow(window_name, 400, 400)
    
    # Test each pose
    poses = list(reference_images.keys())
    current_pose_idx = 0
    
    print("\n" + "=" * 60)
    print("CONTROLS:")
    print("  SPACE - Next emote")
    print("  'q'   - Quit")
    print("=" * 60)
    print(f"\nShowing: {poses[current_pose_idx]}")
    
    while True:
        # Show current pose
        pose_name = poses[current_pose_idx]
        show_reference_image(pose_name, reference_images, window_name)
        
        # Check for key press
        key = cv2.waitKey(30) & 0xFF  # 30ms delay for smooth GIF playback
        
        if key == ord('q'):
            print("\nQuitting...")
            break
        elif key == ord(' '):  # Space bar
            current_pose_idx = (current_pose_idx + 1) % len(poses)
            pose_name = poses[current_pose_idx]
            
            # Check if it's animated
            media = reference_images[pose_name]
            is_animated = isinstance(media, GifPlayer) and len(media.frames) > 1
            anim_text = "ANIMATED" if is_animated else "STATIC"
            
            print(f"\nShowing: {pose_name} [{anim_text}]")
    
    cv2.destroyAllWindows()
    print("\n✓ Test complete!")

if __name__ == "__main__":
    test_gif_display()
