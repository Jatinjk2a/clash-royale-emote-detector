# Changelog - Enhanced Emote Detector

## New Features Added

### 1. Idle Detection System
- **Movement Tracking**: Calculates movement between frames by comparing landmark positions
- **Automatic Idle State**: Shows "IDLE" when no significant movement detected for 30 frames (~1 second)
- **Smart Display**: Reference image window shows "Idle - No movement" message when inactive
- **Movement Indicator**: Real-time movement value displayed on main window
  - Green text = Active movement detected
  - Red text = Below movement threshold

### 2. Four New Emotes
Added support for 4 additional emotes (total now 8):
- **Angry**: Arms crossed, fists clenched (red color)
- **Celebrating**: Arms raised in victory (green color)
- **Confused**: Hand on head, scratching (cyan color)
- **Thumbs Up**: Thumb raised in approval (yellow color)

### 3. Enhanced Visual Feedback
- Movement value displayed in real-time
- Idle status clearly shown on both windows
- Color-coded movement indicator
- Cleaner UI when idle (no false pose detections)

## Technical Changes

### Modified Files
1. **main.py**
   - Added `calculate_movement()` function for movement detection
   - Added idle detection variables and logic
   - Updated pose image and sound mappings for new emotes
   - Enhanced UI to show movement and idle status
   - Prevents sound playback when idle

2. **pose_classifier.py**
   - Extended `pose_labels` dictionary with 4 new emote classes
   - Model now supports 8 emote classes + Unknown

3. **README.md**
   - Documented new idle detection feature
   - Added new emotes to pose classes table
   - Included configuration instructions for sensitivity tuning

### New Files Created
1. **images/angry.png** - Placeholder image for Angry emote
2. **images/celebrating.png** - Placeholder image for Celebrating emote
3. **images/confused.png** - Placeholder image for Confused emote
4. **images/thumbs_up.png** - Placeholder image for Thumbs Up emote
5. **sounds/angry.wav** - Audio for Angry emote (200 Hz tone)
6. **sounds/celebrating.wav** - Audio for Celebrating emote (800 Hz tone)
7. **sounds/confused.wav** - Audio for Confused emote (400 Hz tone)
8. **sounds/thumbs_up.wav** - Audio for Thumbs Up emote (600 Hz tone)
9. **create_sounds.py** - Utility script to generate sound files

## Configuration

### Adjusting Idle Detection Sensitivity
In `main.py`, modify these variables:
```python
movement_threshold = 0.01  # Lower = more sensitive (default: 0.01)
idle_threshold = 30        # Frames before idle (default: 30 frames ≈ 1 second)
```

## Next Steps

To use the new emotes effectively:
1. **Collect Training Data**: Use `data_collector.py` to record samples of each new pose
2. **Retrain Model**: Press 't' in the main application to retrain with new data
3. **Replace Placeholders**: Add custom images and sounds for better experience
4. **Fine-tune**: Adjust movement threshold based on your environment

## Notes
- The pre-trained model (`pose_classifier_model.pkl`) only knows the original 4 emotes
- New emotes will show as "Unknown" until you collect training data and retrain
- Placeholder images are simple text-based - replace with actual emote images for better visuals
- Sound files are simple sine wave tones - replace with actual sound effects for better audio
