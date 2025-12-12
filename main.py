import cv2
import os
import time
import random
import threading
from holistic_detector import HolisticDetector
from pose_classifier import PoseClassifier
import numpy as np

try:
    import pygame
    pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
    pygame.mixer.set_num_channels(8) # Allow up to 8 simultaneous sounds
    AUDIO_AVAILABLE = True
    print("Audio support enabled.")
except ImportError:
    AUDIO_AVAILABLE = False
    print("Pygame not available - audio disabled. Install with: pip install pygame")

try:
    from PIL import Image
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False
    print("PIL not available - GIF support disabled. Install with: pip install pillow")

class GifPlayer:
    """Class to handle GIF animation playback"""
    def __init__(self, gif_path):
        self.frames = []
        self.current_frame = 0
        self.last_update = time.time()
        self.frame_delay = 0.05  # 50ms between frames
        
        if PIL_AVAILABLE and os.path.exists(gif_path):
            try:
                gif = Image.open(gif_path)
                # Check if it's actually an animated image
                if hasattr(gif, 'n_frames') and gif.n_frames > 1:
                    for frame_num in range(gif.n_frames):
                        gif.seek(frame_num)
                        frame = np.array(gif.convert('RGB'))
                        frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
                        self.frames.append(frame)
                    print(f"Loaded GIF with {len(self.frames)} frames: {gif_path}")
                else:
                    # Single frame image (not animated)
                    frame = np.array(gif.convert('RGB'))
                    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
                    self.frames.append(frame)
                    print(f"Loaded static image as single-frame GIF: {gif_path}")
            except Exception as e:
                print(f"Error loading GIF {gif_path}: {e}")
    
    def get_frame(self):
        """Get current frame and advance to next"""
        if not self.frames:
            return None
        
        current_time = time.time()
        if current_time - self.last_update > self.frame_delay:
            self.current_frame = (self.current_frame + 1) % len(self.frames)
            self.last_update = current_time
        
        return self.frames[self.current_frame].copy()
    
    def reset(self):
        """Reset to first frame"""
        self.current_frame = 0
            
def load_reference_images():
    """Load reference images/GIFs for each pose class"""
    images_dir = "images"
    reference_images = {}
    
    # Map pose names to image files (prefer GIF, fallback to JPG/PNG)
    pose_images = {
        "Laughing": "laughing.png",
        "Yawning": "yawning.png", 
        "Crying": "crying.png",
        "Taunting": "taunting.png",
        "Angry": "angry.jpg",  # Using JPG
        "Celebrating": "celebrating.gif",  # Using GIF
        "Confused": "confused.gif",  # Using GIF
        "Thumbs_Up": "thumbs_up.gif"  # Using GIF
    }
    
    for pose_name, filename in pose_images.items():
        image_path = os.path.join(images_dir, filename)
        
        # Check if it's a GIF
        if filename.endswith('.gif'):
            if PIL_AVAILABLE:
                gif_player = GifPlayer(image_path)
                if gif_player.frames:
                    reference_images[pose_name] = gif_player
                    print(f"Loaded GIF for {pose_name}: {filename}")
                else:
                    print(f"Could not load GIF: {image_path}")
            else:
                print(f"PIL not available, cannot load GIF: {image_path}")
        else:
            # Load static image (PNG/JPG)
            if os.path.exists(image_path):
                img = cv2.imread(image_path)
                if img is not None:
                    reference_images[pose_name] = img
                    print(f"Loaded reference image for {pose_name}: {filename}")
                else:
                    print(f"Could not load image: {image_path}")
            else:
                print(f"Reference image not found: {image_path}")
    
    return reference_images

def play_pose_sound(pose_name):
    """Play sound for the detected pose (overlapping with previous sounds)"""
    if not AUDIO_AVAILABLE:
        return
    
    try:
        # Map pose names to sound files (using your new sounds)
        sound_files = {
            "Laughing": "laughing.mp3",
            "Yawning": "yawning.mp3",
            "Crying": "crying.mp3",
            "Taunting": "taunting.mp3",
            "Angry": "videoplayback.mp3",  # Using your new angry sound
            "Celebrating": "celebrating.wav",
            "Confused": "Confused Hog rider.mp4",  # Using your confused sound
            "Thumbs_Up": "thumbs_up.mp3"  # Using MP3 version
        }
        
        if pose_name in sound_files:
            sound_path = os.path.join("sounds", sound_files[pose_name])
            if os.path.exists(sound_path):
                def play_sound():
                    try:
                        sound = pygame.mixer.Sound(sound_path)
                        sound.play()
                    except Exception as e:
                        print(f"Error playing sound: {e}")
                
                sound_thread = threading.Thread(target=play_sound)
                sound_thread.daemon = True
                sound_thread.start()
            else:
                print(f"Sound file not found: {sound_path}")
    except Exception as e:
        print(f"Error with audio: {e}")

def show_reference_image(pose_name, reference_images, window_name="Reference Image"):
    """Show reference image/GIF for the detected pose in a persistent window"""
    if pose_name in reference_images:
        media = reference_images[pose_name]
        
        # Check if it's a GIF player or static image
        if isinstance(media, GifPlayer):
            # Get current frame from GIF
            img = media.get_frame()
            if img is None:
                # Fallback to blank if GIF failed
                blank_img = np.zeros((400, 300, 3), dtype=np.uint8)
                cv2.imshow(window_name, blank_img)
                return
        else:
            # Static image
            img = media.copy()
        
        # Resize reference image to fit a reasonable window while keeping aspect ratio
        max_w, max_h = 360, 360
        h, w = img.shape[:2]
        scale = min(max_w / w, max_h / h, 1.0)
        if scale < 1.0:
            new_w, new_h = int(w * scale), int(h * scale)
            img = cv2.resize(img, (new_w, new_h), interpolation=cv2.INTER_AREA)
        cv2.imshow(window_name, img)
    else:
        # Show a default/blank image if pose not found
        blank_img = np.zeros((400, 300, 3), dtype=np.uint8)
        cv2.imshow(window_name, blank_img)

def calculate_movement(current_landmarks, previous_landmarks):
    """Calculate movement between two sets of landmarks"""
    if current_landmarks is None or previous_landmarks is None:
        return 0.0
    
    # Calculate average distance moved across all landmarks
    distances = np.linalg.norm(current_landmarks - previous_landmarks, axis=1)
    avg_movement = np.mean(distances)
    return avg_movement

def main():
    """Main function to run the holistic detector with pose classification"""
    # Initialize detector and classifier
    detector = HolisticDetector()
    classifier = PoseClassifier()
    
    # Load reference images
    print("Loading reference images...")
    reference_images = load_reference_images()
    
    # Initialize webcam
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open webcam")
        return
    
    print("MediaPipe Holistic Detector with Pose Classification Started!")
    print("Press 'q' to quit, 's' to save screenshot, 't' to train model")
    print("Reference image window will update with detected poses.")
    print("Idle detection enabled - emote display only when movement detected.")
    
    # Initialize reference image window (allow manual resizing)
    reference_window_name = "Reference Image"
    cv2.namedWindow(reference_window_name, cv2.WINDOW_NORMAL)
    # Optionally set an initial size that's reasonable on most screens
    try:
        cv2.resizeWindow(reference_window_name, 360, 360)
    except Exception:
        # Some OpenCV builds on certain platforms may not support resizeWindow; ignore failures
        pass
    
    # Show initial blank reference image (will be resized by window)
    blank_img = np.zeros((400, 300, 3), dtype=np.uint8)
    cv2.putText(blank_img, "Waiting for movement...", (20, 200), 
               cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
    cv2.imshow(reference_window_name, blank_img)
    
    # Variables for sound timing
    last_sound_time = 0
    sound_cooldown = 0.5  # Minimum time between sounds in seconds
    
    # Variables for movement detection
    previous_landmarks = None
    movement_threshold = 0.01  # Threshold for detecting significant movement
    idle_frames = 0
    idle_threshold = 30  # Number of frames before considering idle
    is_idle = True
    
    while True:
        # Read frame from webcam
        ret, frame = cap.read()
        
        if not ret:
            print("Error: Could not read frame")
            break
        
        frame = cv2.flip(frame, 1)
        
        # Detect landmarks
        results = detector.detect(frame)
        
        # Draw landmarks
        frame = detector.draw_landmarks(frame, results)
        
        # Get landmark data and classify pose
        landmark_data = detector.get_landmark_data(results)
        pose_landmarks = landmark_data.get('pose')
        
        # Calculate movement for idle detection
        current_movement = 0.0
        if pose_landmarks is not None:
            if previous_landmarks is not None:
                current_movement = calculate_movement(pose_landmarks, previous_landmarks)
            previous_landmarks = pose_landmarks.copy()
        
        # Update idle state based on movement
        if current_movement > movement_threshold:
            idle_frames = 0
            is_idle = False
        else:
            idle_frames += 1
            if idle_frames > idle_threshold:
                is_idle = True
        
        # Classify pose if landmarks are detected and not idle
        pose_prediction = "No Pose"
        confidence = 0.0
        all_confidences = {}
        
        if pose_landmarks is not None and not is_idle:
            pose_prediction, confidence = classifier.predict(pose_landmarks)
            # Get confidence for all classes
            all_confidences = classifier.get_all_confidences(pose_landmarks)
        
        # Show current pose in the reference window
        if is_idle:
            # Show idle message
            idle_img = np.zeros((400, 300, 3), dtype=np.uint8)
            cv2.putText(idle_img, "Idle - No movement", (30, 200), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (100, 100, 100), 2)
            cv2.imshow(reference_window_name, idle_img)
        elif pose_prediction != "No Pose":  # Show the pose with highest confidence
            show_reference_image(pose_prediction, reference_images, reference_window_name)
        else:  # Show "no pose" message if no pose landmarks detected
            show_reference_image(None, reference_images, reference_window_name)
        
        # Play sound with cooldown to avoid too frequent sounds (only when not idle)
        current_time = time.time()
        if (pose_prediction != "No Pose" and not is_idle and
            current_time - last_sound_time >= sound_cooldown):
            play_pose_sound(pose_prediction)
            last_sound_time = current_time
        
        # Add info text
        cv2.putText(frame, "MediaPipe Holistic Detection", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        # Show idle status or pose prediction
        if is_idle:
            cv2.putText(frame, "Status: IDLE (No movement)", (10, 70), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (100, 100, 100), 2)
        else:
            # Show pose prediction with color coding based on confidence
            if confidence > 0.7:
                color = (0, 255, 0)  # Green for high confidence
            elif confidence > 0.4:
                color = (0, 255, 255)  # Yellow for medium confidence
            else:
                color = (0, 0, 255)  # Red for low confidence
            
            cv2.putText(frame, f"Pose: {pose_prediction} ({confidence:.2f})", (10, 70), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
        
        # Show movement indicator
        movement_color = (0, 255, 0) if current_movement > movement_threshold else (0, 0, 255)
        cv2.putText(frame, f"Movement: {current_movement:.4f}", (10, 100), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, movement_color, 2)
        
        # Show all confidences for debugging (only when not idle)
        if all_confidences and not is_idle:
            y_offset = 130
            for i, (pose_name, conf) in enumerate(all_confidences.items()):
                if conf > 0.1:  # Only show confidences above 10%
                    cv2.putText(frame, f"{pose_name}: {conf:.2f}", (10, y_offset + i*25), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        cv2.putText(frame, "Press 'q' to quit, 's' to save, 't' to train", (10, frame.shape[0] - 20), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        # Display frame
        cv2.imshow('MediaPipe Holistic Detection', frame)
        
        # Handle key presses
        key = cv2.waitKey(1) & 0xFF
        
        if key == ord('q'):
            print("Quitting...")
            break
        elif key == ord('s'):
            # Save screenshot
            cv2.imwrite('holistic_detection_screenshot.png', frame)
            print("Screenshot saved as 'holistic_detection_screenshot.png'")
        elif key == ord('t'):
            # Train model with collected data
            from data_collector import PoseDataCollector
            collector = PoseDataCollector()
            X, y = collector.load_sample_data()
            if X is not None:
                print("Model retrained with real data!")
            else:
                print("No data to train with. Collect some data first!")
    
    # Cleanup
    cap.release()
    cv2.destroyAllWindows()
    detector.release()
    print("Detection stopped successfully!")

if __name__ == "__main__":
    main()