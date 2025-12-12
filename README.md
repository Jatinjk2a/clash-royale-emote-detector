# Clash Royale Emote Detector

[![Python](https://img.shields.io/badge/Python-3.7%2B-blue.svg)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.8%2B-green.svg)](https://opencv.org/)
[![MediaPipe](https://img.shields.io/badge/MediaPipe-0.10%2B-orange.svg)](https://mediapipe.dev/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A real-time pose classifier for Clash Royale emotes built using **MediaPipe** for landmark detection and **scikit-learn** for machine learning classification. Features animated GIF support, idle detection, and 8 different emotes!

![Clash Royale Emote Detector in Action](example.png)

## 🎮 Demo

Perform Clash Royale emotes in front of your webcam and watch them get detected in real-time! The system displays animated GIFs and plays sounds for each detected emote. 

## 📋 Table of Contents

- [Features](#-features)
- [The 8 Emotes](#-the-8-emotes)
- [Installation](#-installation)
- [Quick Start](#-quick-start)
- [Usage](#-usage)
- [Documentation](#-documentation)
- [Requirements](#-requirements)
- [Contributing](#-contributing)
- [License](#-license)

## ✨ Features

- 🎯 **Pose Detection**: Full body pose with 33 landmarks using MediaPipe
- 👤 **Face Detection**: 468 facial landmarks for detailed expression tracking
- 🤚 **Hand Detection**: Left and right hand with 21 landmarks each
- 🤖 **ML Classification**: RandomForest model to classify 8 different poses
- ⚡ **Real-time Processing**: Live webcam feed with instant pose prediction
- 💤 **Idle Detection**: Automatically detects when no movement is happening
- 📊 **Movement Tracking**: Monitors body movement to distinguish active poses from stillness
- 🎬 **Animated GIF Support**: Display animated GIFs for emotes (Celebrating, Confused, Thumbs Up)
- 📚 **Data Collection**: Easy-to-use tool to collect training data for custom poses
- 🎨 **Visualization**: Colored landmarks and connections with pose labels
- 📸 **Screenshot Capture**: Save detection results
- 🔊 **Audio Feedback**: Plays sounds for detected emotes (with pygame)

## 🚀 Installation

### Prerequisites
- Python 3.7 or higher
- Webcam
- Good lighting for best results

### Setup

1. **Clone the repository**
```bash
git clone https://github.com/Jatinjk2a/clash-royale-emote-detector.git
cd clash-royale-emote-detector
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

**Dependencies include:**
- `opencv-python` - Image/video processing
- `mediapipe` - Pose detection
- `numpy` - Array operations
- `scikit-learn` - Machine learning
- `pygame` - Audio playback
- `pillow` - GIF animation support

> **Note**: Pillow is required for animated GIF support. If you only want static images, you can skip it.

## 🎯 Quick Start

### ⚠️ IMPORTANT: Training Required

The pre-trained model only works with the original 4 emotes. To use all 8 emotes, you need to train the model with your own data.

### 3 Simple Steps

#### **Step 1: Collect Training Data** (10-15 minutes)
```bash
python data_collector.py
```
- Press **0-7** to select each pose
- Press **'a'** to start auto-collection (collects 100 samples)
- Hold the pose steady
- Press **'s'** to save when done

#### **Step 2: Train the Model** (1 minute)
```bash
python train_model.py
```
- Automatically loads your collected data
- Trains the AI model
- Saves to `pose_classifier_model.pkl`

#### **Step 3: Run the Detector**
```bash
python main.py
```
- All 8 emotes now work!
- Idle detection active
- Animated GIFs playing
- Sounds for each emote

### 🧪 Quick Test (Optional)

Test the system without collecting real data:
```bash
python train_model.py --sample
```
Creates fake training data for testing (won't detect poses accurately).

### 📖 Detailed Documentation

For complete instructions, see:
- **[QUICK_START.md](QUICK_START.md)** - Step-by-step beginner guide
- **[POSE_REFERENCE.md](POSE_REFERENCE.md)** - How to perform each pose correctly
- **[WORKFLOW.txt](WORKFLOW.txt)** - Visual workflow diagram
- **[GIF_SUPPORT.md](GIF_SUPPORT.md)** - GIF animation guide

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

## 📁 Project Structure

```
clash-royale-emote-detector/
├── main.py                      # Main detector application
├── holistic_detector.py         # MediaPipe pose detection
├── pose_classifier.py           # ML model for classification
├── data_collector.py            # Training data collection tool
├── train_model.py               # Model training script
├── test_gif_display.py          # GIF display test utility
├── images/                      # Emote images and GIFs
├── sounds/                      # Audio files for emotes
├── pose_data/                   # Training data storage
└── docs/                        # Documentation files
```

## 🤝 Contributing

Contributions are welcome! Here are some ways you can contribute:

- 🐛 Report bugs and issues
- 💡 Suggest new features or emotes
- 📝 Improve documentation
- 🎨 Add better emote images/GIFs
- 🔊 Add better sound effects
- 🧪 Add tests

### How to Contribute

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 🐛 Troubleshooting

### Common Issues

**Camera not opening**
- Close other applications using the webcam
- Check camera permissions
- Try a different camera index in the code

**GIFs not animating**
- Install Pillow: `pip install pillow`
- Check if GIF file has multiple frames

**Poses not detecting well**
- Collect more training data (200+ samples per pose)
- Ensure good lighting
- Make sure full body is visible
- Make poses more distinct

**Sound not playing**
- Install pygame: `pip install pygame`
- Check if sound files exist in `sounds/` folder
- Some formats may not work - convert to MP3 or WAV

**"No training data found"**
- Run `data_collector.py` first
- Collect samples for each pose
- Press 's' to save before quitting

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **MediaPipe** - For the amazing pose detection framework
- **OpenCV** - For computer vision tools
- **scikit-learn** - For machine learning capabilities
- **Clash Royale** - For the emote inspiration

## 📧 Contact

**Jatin** - [@Jatinjk2a](https://github.com/Jatinjk2a)

Project Link: [https://github.com/Jatinjk2a/clash-royale-emote-detector](https://github.com/Jatinjk2a/clash-royale-emote-detector)

---

⭐ **Star this repo** if you found it helpful!

Made with ❤️ and Python
- `l` - Load previously saved data
- `t` - Train model with current data
- `q` - Quit

**Main Detector** (`main.py`):
- `q` - Quit
- `s` - Save screenshot
- `t` - Retrain model

### Idle Detection

The system includes intelligent idle detection:
- Monitors body movement between frames
- Shows "IDLE" when no significant movement for ~1 second
- Prevents false emote detections when sitting still
- Automatically resumes when movement detected

Adjust sensitivity in `main.py`:
```python
movement_threshold = 0.01  # Lower = more sensitive
idle_threshold = 30        # Frames before idle state
```

## 🛠️ Requirements

- **Python**: 3.7 or higher
- **OpenCV**: 4.8+
- **MediaPipe**: 0.10+
- **NumPy**: 1.24+
- **scikit-learn**: 1.3+
- **pygame**: 2.5+ (for audio)
- **Pillow**: 10.0+ (for GIF support)