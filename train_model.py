#!/usr/bin/env python3
"""
Simple script to train the pose classifier model with collected data
"""

import os
import numpy as np
from pose_classifier import PoseClassifier

def train_from_collected_data():
    """Train model from collected data in pose_data directory"""
    
    print("=" * 60)
    print("POSE CLASSIFIER TRAINING SCRIPT")
    print("=" * 60)
    
    data_dir = "pose_data"
    features_file = os.path.join(data_dir, "pose_features_latest.npy")
    labels_file = os.path.join(data_dir, "pose_labels_latest.npy")
    
    # Check if data exists
    if not os.path.exists(features_file) or not os.path.exists(labels_file):
        print("\n❌ ERROR: No training data found!")
        print("\nYou need to collect training data first:")
        print("1. Run: python data_collector.py")
        print("2. For each pose (0-7):")
        print("   - Press the number key to select the pose")
        print("   - Get into position")
        print("   - Press 'a' to start auto-collection")
        print("   - Hold the pose while it collects 100 samples")
        print("3. Press 's' to save your data")
        print("4. Run this script again to train")
        print("\n" + "=" * 60)
        return False
    
    # Load data
    print("\n📂 Loading training data...")
    try:
        X = np.load(features_file)
        y = np.load(labels_file)
        print(f"✓ Loaded {len(X)} samples")
        
        # Show distribution
        unique, counts = np.unique(y, return_counts=True)
        print("\n📊 Data distribution:")
        
        pose_labels = {
            0: "Laughing",
            1: "Yawning", 
            2: "Crying",
            3: "Taunting",
            4: "Angry",
            5: "Celebrating",
            6: "Confused",
            7: "Thumbs_Up"
        }
        
        for label, count in zip(unique, counts):
            pose_name = pose_labels.get(int(label), f"Unknown_{label}")
            print(f"  {pose_name}: {count} samples")
        
        # Check if we have enough data
        if len(X) < 50:
            print("\n⚠️  WARNING: You have very few samples!")
            print("   Recommended: At least 100 samples per pose")
            print("   Current total:", len(X))
            response = input("\nContinue anyway? (y/n): ")
            if response.lower() != 'y':
                print("Training cancelled.")
                return False
        
    except Exception as e:
        print(f"❌ Error loading data: {e}")
        return False
    
    # Train model
    print("\n🤖 Training model...")
    print("This may take a minute...")
    
    try:
        classifier = PoseClassifier()
        classifier.train_model(X, y)
        print("\n✓ Model trained successfully!")
        print(f"✓ Model saved to: pose_classifier_model.pkl")
        
    except Exception as e:
        print(f"❌ Error training model: {e}")
        return False
    
    print("\n" + "=" * 60)
    print("🎉 TRAINING COMPLETE!")
    print("=" * 60)
    print("\nYou can now run: python main.py")
    print("The detector will use your trained model!")
    print()
    
    return True

def create_sample_training_data():
    """Create minimal sample data for testing (not recommended for real use)"""
    
    print("\n⚠️  Creating SAMPLE training data...")
    print("This is just for testing - collect real data for actual use!")
    
    from pose_classifier import PoseClassifier
    
    classifier = PoseClassifier()
    
    # Create synthetic data (random features)
    samples_per_class = 50
    num_classes = 8
    feature_dim = 20
    
    X = []
    y = []
    
    for class_id in range(num_classes):
        # Generate random features with some class-specific bias
        for _ in range(samples_per_class):
            features = np.random.randn(feature_dim) + class_id * 0.5
            X.append(features)
            y.append(class_id)
    
    X = np.array(X)
    y = np.array(y)
    
    # Save sample data
    os.makedirs("pose_data", exist_ok=True)
    np.save("pose_data/pose_features_latest.npy", X)
    np.save("pose_data/pose_labels_latest.npy", y)
    
    print(f"✓ Created {len(X)} sample data points")
    print("✓ Saved to pose_data/")
    
    # Train with sample data
    print("\n🤖 Training with sample data...")
    classifier.train_model(X, y)
    print("✓ Sample model trained!")
    
    print("\n⚠️  IMPORTANT: This model won't work well!")
    print("   Collect real data using: python data_collector.py")

if __name__ == "__main__":
    import sys
    
    # Check for --sample flag
    if "--sample" in sys.argv:
        print("Creating sample training data for testing...")
        create_sample_training_data()
    else:
        success = train_from_collected_data()
        
        if not success:
            print("\n💡 TIP: Use --sample flag to create test data:")
            print("   python train_model.py --sample")
            print("   (Not recommended for real use!)")
