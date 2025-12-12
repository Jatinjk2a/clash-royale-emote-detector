# Clash Royale Emote Detector

A pose classifier for Clash Royale emotes built using MediaPipe for landmark detection and scikit-learn for machine learning classification.

![Clash Royale Emote Detector in Action](example.png) 

## Features

- **Pose Detection**: Full body pose with 33 landmarks
- **Face Detection**: 468 facial landmarks
- **Hand Detection**: Left and right hand with 21 landmarks each
- **Pose Classification**: ML model (RandomForest) to classify poses
- **Real-time Processing**: Live webcam feed processing with pose prediction
- **Idle Detection**: Automatically detects when no movement is happening and shows idle state
- **Movement Tracking**: Monitors body movement to distinguish active poses from stillness
- **Animated GIF Support**: Display animated GIFs for emotes (Celebrating, Confused, Thumbs Up)
- **Data Collection**: Tool to collect training data for custom poses
- **Visualization**: Colored landmarks and connections with pose labels
- **Screenshot Capture**: Save detection results
- **Audio Feedback**: Plays sounds for detected emotes (with pygame)

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

**Note**: Pillow is required for GIF animation support. If you only want static images, you can skip it.

## Usage

### ⚠️ IMPORTANT: Training Required for New Emotes

The pre-trained model only works with the original 4 emotes. To use all 8 emotes, follow these steps:

### Quick Start (3 Steps)

**Step 1: Collect Training Data (10-15 minutes)**
```bash
python data_collector.py
```
- Press 0-7 to select each pose
- Press 'a' to auto-collect 100 samples
- Press 's' to save when done

**Step 2: Train the Model (1 minute)**
```bash
python train_model.py
```
- Trains the AI with your collected data
- Creates `pose_classifier_model.pkl`

**Step 3: Run the Detector**
```bash
python main.py
```
- All 8 emotes now work!
- Idle detection active

📖 **See [QUICK_START.md](QUICK_START.md) for detailed instructions**

### Controls

- **'q'**: Quit the application
- **'s'**: Save a screenshot of the current detection
- **'t'**: Retrain the model with sample data

### Idle Detection

The system now includes intelligent idle detection:
- **Movement Tracking**: Monitors body movement between frames
- **Idle State**: When no significant movement is detected for ~1 second (30 frames), the system enters idle mode
- **No False Positives**: Prevents showing emotes when you're just sitting still
- **Movement Indicator**: Real-time movement value displayed on screen (green when active, red when idle)
- **Automatic Resume**: Starts detecting emotes again as soon as movement is detected

You can adjust the sensitivity by modifying these values in `main.py`:
- `movement_threshold = 0.01` - Lower values = more sensitive to small movements
- `idle_threshold = 30` - Number of frames before entering idle state

### Data Collection

To collect your own training data:
```bash
python data_collector.py
```

## Files

- `holistic_detector.py`: Core detector class with MediaPipe integration
- `pose_classifier.py`: ML model for pose classification using Random Forest
- `data_collector.py`: Tool for collecting training data and model training
- `main.py`: Main application script with pose classification
- `requirements.txt`: Python dependencies

## Pose Classes

The model can classify the following poses:

### Original Emotes
| Emote | Description | Reference |
|-------|-------------|-----------|
| **Laughing** | Hands on waist, mouth wide open | <img src="images/laughing.png" width="100" height="100"> |
| **Yawning** | Hands over mouth | <img src="images/yawning.png" width="100" height="100"> |
| **Crying** | Hands covering face | <img src="images/crying.png" width="100" height="100"> |
| **Taunting** | Balled fists close to face | <img src="images/taunting.png" width="100" height="100"> |

### New Emotes (Added)
| Emote | Description | Reference |
|-------|-------------|-----------|
| **Angry** | Arms crossed, fists clenched | <img src="images/angry.png" width="100" height="100"> |
| **Celebrating** | Arms raised up in victory | <img src="images/celebrating.png" width="100" height="100"> |
| **Confused** | Hand on head, scratching | <img src="images/confused.png" width="100" height="100"> |
| **Thumbs Up** | Thumb raised in approval | <img src="images/thumbs_up.png" width="100" height="100"> |

**Note**: The new emotes have placeholder images and sounds. You'll need to retrain the model with actual training data for these poses to work properly. Use `data_collector.py` to collect training samples.

## Requirements

- Python 3.7+
- OpenCV 4.8+
- MediaPipe 0.10+
- NumPy 1.24+
- scikit-learn 1.3+