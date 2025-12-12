# GIF Animation Support

## What's New

The emote detector now supports **animated GIF files** for emote displays! This makes the emotes much more dynamic and engaging.

## Current Media Files

### Animated GIFs (3)
- **Celebrating** - `celebrating.gif` (static image in GIF format)
- **Confused** - `confused.gif` (11 frames animated)
- **Thumbs Up** - `thumbs_up.gif` (41 frames animated)

### Static Images (5)
- **Laughing** - `laughing.png`
- **Yawning** - `yawning.png`
- **Crying** - `crying.png`
- **Taunting** - `taunting.png`
- **Angry** - `angry.jpg`

## Sound Files Used

The system now uses your custom sound files:
- **Laughing** - `laughing.mp3`
- **Yawning** - `yawning.mp3`
- **Crying** - `crying.mp3`
- **Taunting** - `taunting.mp3`
- **Angry** - `videoplayback.mp3` (your custom angry sound)
- **Celebrating** - `celebrating.wav`
- **Confused** - `Confused Hog rider.mp4` (your custom confused sound)
- **Thumbs Up** - `thumbs_up.mp3`

## How It Works

### GIF Animation
- GIFs are loaded frame-by-frame using PIL (Pillow)
- Each frame is displayed in sequence at ~20 FPS (50ms per frame)
- Animation loops continuously while the pose is detected
- Smooth playback without blocking the main detection loop

### Fallback Support
- If PIL is not installed, GIFs won't load (install with: `pip install pillow`)
- Static images (PNG/JPG) work without PIL
- System gracefully handles missing files

## Installation

Make sure you have Pillow installed for GIF support:

```bash
pip install pillow
```

Or install all requirements:

```bash
pip install -r requirements.txt
```

## Adding Your Own GIFs

### Step 1: Prepare Your GIF
- Recommended size: 300x300 to 500x500 pixels
- Keep file size reasonable (< 5MB)
- Frame rate: 10-30 FPS works well
- Format: Standard GIF with multiple frames

### Step 2: Add to Images Folder
Place your GIF in the `images/` folder with the appropriate name:
- `laughing.gif`
- `yawning.gif`
- `crying.gif`
- `taunting.gif`
- `angry.gif`
- `celebrating.gif`
- `confused.gif`
- `thumbs_up.gif`

### Step 3: Update main.py (if needed)
The code already looks for GIF files first. If you want to change the priority:

```python
pose_images = {
    "Laughing": "laughing.gif",  # Will use GIF if available
    "Yawning": "yawning.png",    # Will use PNG
    # ... etc
}
```

## Performance Notes

- **GIF Loading**: Happens once at startup, all frames loaded into memory
- **Playback**: Very efficient, just cycling through pre-loaded frames
- **Memory**: Each GIF uses ~1-5MB depending on size and frame count
- **CPU**: Minimal impact, no decoding during playback

## Troubleshooting

### GIFs not animating
- Check if PIL is installed: `pip install pillow`
- Verify GIF has multiple frames (some "GIFs" are actually static images)
- Check console output for loading errors

### GIF looks choppy
- Adjust frame delay in `GifPlayer` class:
  ```python
  self.frame_delay = 0.05  # Lower = faster, higher = slower
  ```

### GIF too large/small
- The system auto-resizes to fit 360x360 window
- Aspect ratio is preserved
- Original GIF size doesn't matter much

### Sound not playing
- Check if sound file exists in `sounds/` folder
- Verify pygame is installed: `pip install pygame`
- Some formats (like .mp4) may not work with pygame - convert to .mp3 or .wav

## Converting Videos to GIFs

If you have video files you want to use as GIFs:

### Using Online Tools
- ezgif.com - Simple online converter
- cloudconvert.com - Supports many formats

### Using FFmpeg (Command Line)
```bash
ffmpeg -i input.mp4 -vf "fps=15,scale=400:-1:flags=lanczos" output.gif
```

### Using Python
```python
from moviepy.editor import VideoFileClip

clip = VideoFileClip("input.mp4")
clip.resize(width=400).write_gif("output.gif", fps=15)
```

## Tips for Best Results

✓ **Size**: 300-500px works best for the reference window
✓ **Frames**: 10-50 frames is ideal (more = larger file)
✓ **Duration**: 1-3 second loops work great
✓ **Colors**: Bright, high-contrast GIFs are more visible
✓ **File Size**: Keep under 5MB for fast loading

## Future Enhancements

Possible improvements:
- Variable frame rates per GIF
- Pause/resume animation
- Reverse playback
- Speed controls
- Video file support (MP4, WebM)
- Transparency support

---

Enjoy your animated emotes! 🎮✨
