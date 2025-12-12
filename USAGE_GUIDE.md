# Usage Guide - Enhanced Emote Detector

## Quick Start

```bash
python main.py
```

## Understanding the Interface

### Main Window (Webcam Feed)
Shows your live video with pose landmarks overlaid:
- **Green lines**: Body pose skeleton
- **Red/Yellow circles**: Joint landmarks
- **Status text**: Shows current state (Idle or Active pose)
- **Movement indicator**: Real-time movement value
  - Green = Active (movement > threshold)
  - Red = Idle (movement < threshold)
- **Confidence scores**: Shows detection confidence for all poses

### Reference Window
Displays the detected emote image:
- Shows emote image when pose is detected
- Shows "Idle - No movement" when no movement
- Shows blank when no pose landmarks detected

## How Idle Detection Works

1. **Movement Calculation**: System compares your current pose to the previous frame
2. **Threshold Check**: If movement < 0.01, it's considered "still"
3. **Frame Counter**: Must be still for 30 consecutive frames (~1 second)
4. **Idle State**: Once idle, no emotes are detected or displayed
5. **Resume**: Any movement above threshold immediately resumes detection

### Why Idle Detection?
- Prevents false positives when sitting still
- Reduces CPU usage when inactive
- Cleaner user experience
- No random emote triggers

## Testing the New Emotes

Since the pre-trained model doesn't know the new emotes yet, here's how to train it:

### Step 1: Collect Training Data
```bash
python data_collector.py
```

Follow the prompts to:
1. Choose a pose name (e.g., "Angry", "Celebrating")
2. Get into position
3. Press 's' to start recording (records 100 frames)
4. Repeat for each emote

### Step 2: Retrain the Model
While running `main.py`, press **'t'** to retrain with collected data.

### Step 3: Test Your Emotes
Perform each pose and watch the detection!

## Customization Tips

### Adjust Movement Sensitivity
Edit `main.py` around line 150:
```python
movement_threshold = 0.01  # Try 0.005 for more sensitive, 0.02 for less
idle_threshold = 30        # Try 60 for longer delay, 15 for quicker
```

### Add Your Own Emote Images
Replace the placeholder images in `images/` folder:
- Use PNG format
- Recommended size: 300x300 pixels
- Name must match the pose label (e.g., `angry.png`)

### Add Your Own Sounds
Replace the generated sounds in `sounds/` folder:
- Supports .mp3 and .wav formats
- Keep duration short (0.5-2 seconds)
- Name must match the pose label (e.g., `angry.wav`)

## Keyboard Controls

| Key | Action |
|-----|--------|
| **q** | Quit application |
| **s** | Save screenshot |
| **t** | Retrain model with collected data |

## Troubleshooting

### "No movement detected" but I'm moving
- Lower the `movement_threshold` value
- Check if webcam is working properly
- Ensure good lighting

### Emotes not detecting correctly
- Collect more training data (100+ samples per pose)
- Retrain the model
- Ensure distinct poses (different body positions)

### New emotes showing as "Unknown"
- This is expected! The pre-trained model doesn't know them yet
- Collect training data and retrain

### Audio not playing
- Install pygame: `pip install pygame`
- Check if sound files exist in `sounds/` folder
- Verify file format (.mp3 or .wav)

## Performance Tips

- **Good Lighting**: Helps MediaPipe detect landmarks better
- **Clear Background**: Reduces false detections
- **Full Body Visible**: Ensure camera can see your whole body
- **Distinct Poses**: Make each emote clearly different
- **Hold Pose**: Hold each pose for 1-2 seconds for better detection

## Advanced: Creating New Emotes

1. **Design the Pose**: Think of a unique body position
2. **Create Image**: Add image to `images/[emote_name].png`
3. **Create Sound**: Add sound to `sounds/[emote_name].wav`
4. **Update Code**: Add to `pose_labels` in `pose_classifier.py`
5. **Update Mappings**: Add to dictionaries in `main.py`
6. **Collect Data**: Use `data_collector.py` to record samples
7. **Train**: Press 't' to retrain the model

## Example Workflow

```bash
# 1. Start the detector
python main.py

# 2. Test existing emotes (Laughing, Yawning, Crying, Taunting)
# These should work with the pre-trained model

# 3. Collect data for new emotes
# Press 'q' to quit, then:
python data_collector.py
# Record samples for: Angry, Celebrating, Confused, Thumbs_Up

# 4. Restart and retrain
python main.py
# Press 't' to retrain with new data

# 5. Test all 8 emotes!
```

Enjoy your enhanced emote detector! 🎮
