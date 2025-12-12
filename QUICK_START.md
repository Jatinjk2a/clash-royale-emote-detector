# Quick Start Guide - Training Your Emote Detector

## The Problem
The pre-trained model only knows 4 emotes (Laughing, Yawning, Crying, Taunting). To use all 8 emotes including the new ones (Angry, Celebrating, Confused, Thumbs Up), you need to train the model with your own data.

## Solution: 3 Simple Steps

### Step 1: Collect Training Data (10-15 minutes)

```bash
python data_collector.py
```

**What to do:**
1. Window opens showing your webcam
2. Press **'0'** to start with "Laughing"
3. Get into the laughing pose (hands on waist, mouth open)
4. Press **'a'** to start auto-collection
5. Hold the pose steady - it will collect 100 samples automatically
6. When done, it moves to the next pose automatically
7. Repeat for all 8 poses (or just the ones you want)
8. Press **'s'** to save your data
9. Press **'q'** to quit

**Tips:**
- Make sure your whole body is visible in the camera
- Hold each pose steady for best results
- Good lighting helps!
- You can skip poses you don't want (just press the next number)

### Step 2: Train the Model (1 minute)

```bash
python train_model.py
```

This will:
- Load your collected data
- Train the machine learning model
- Save the trained model to `pose_classifier_model.pkl`

**Expected output:**
```
✓ Loaded 800 samples
📊 Data distribution:
  Laughing: 100 samples
  Yawning: 100 samples
  ...
🤖 Training model...
✓ Model trained successfully!
```

### Step 3: Run the Detector

```bash
python main.py
```

Now all 8 emotes should work! Try each pose and watch it detect them.

---

## Quick Test (Without Real Data)

If you just want to test the system quickly without collecting data:

```bash
python train_model.py --sample
```

This creates fake training data and trains a model. **Warning:** It won't detect poses accurately, but you can see how the system works.

---

## Troubleshooting

### "No training data found"
- You need to run `data_collector.py` first and collect samples
- Make sure you pressed 's' to save the data

### "You have very few samples"
- Collect at least 100 samples per pose for good accuracy
- Run `data_collector.py` again and collect more

### Poses not detecting correctly
- Collect more training data (200+ samples per pose is better)
- Make sure poses are distinct from each other
- Ensure good lighting and full body visible

### Camera not opening
- Check if another app is using the camera
- Try closing other video apps
- Check camera permissions

---

## Detailed Workflow

### For Each Pose:

1. **Select pose** (press 0-7):
   - 0 = Laughing (hands on waist, mouth open)
   - 1 = Yawning (hands over mouth)
   - 2 = Crying (hands covering face)
   - 3 = Taunting (fists near face)
   - 4 = Angry (arms crossed, fists clenched)
   - 5 = Celebrating (arms raised up)
   - 6 = Confused (hand on head)
   - 7 = Thumbs Up (thumb raised)

2. **Get into position**
   - Make the pose clear and distinct
   - Ensure your whole body is visible

3. **Start collection** (press 'a')
   - Green circle = collecting
   - Red circle = no pose detected (adjust position)
   - Counter shows progress (0/100 → 100/100)

4. **Wait for completion**
   - System automatically moves to next pose
   - Or press another number to skip to a different pose

5. **Save when done** (press 's')
   - Saves all collected data
   - You can add more later by loading ('l') and collecting more

### Training Tips:

- **Minimum:** 50 samples per pose (system will warn you)
- **Recommended:** 100 samples per pose
- **Best:** 200+ samples per pose with variations
- **Variations:** Try slight angle changes, different distances from camera

---

## File Structure After Training

```
clash-royale-emote-detector/
├── pose_data/                          # Your training data
│   ├── pose_features_latest.npy       # Feature vectors
│   ├── pose_labels_latest.npy         # Labels
│   └── pose_metadata_latest.json      # Info about data
├── pose_classifier_model.pkl          # Trained model (created by training)
├── data_collector.py                  # Run this first
├── train_model.py                     # Run this second
└── main.py                            # Run this last
```

---

## Common Questions

**Q: Do I need to collect data for all 8 poses?**
A: No! Collect only the poses you want to use. The model will work with whatever you train it on.

**Q: Can I add more data later?**
A: Yes! Run `data_collector.py`, press 'l' to load existing data, collect more, then press 's' to save.

**Q: How long does training take?**
A: Usually 10-30 seconds depending on your computer.

**Q: Can I use the old 4-pose model?**
A: Yes, if you have the old `pose_classifier_model.pkl`, it will work with the original 4 poses.

**Q: What if I want to add my own custom emote?**
A: 
1. Add it to `pose_labels` in `data_collector.py` and `pose_classifier.py`
2. Add image to `images/` folder
3. Add sound to `sounds/` folder
4. Update mappings in `main.py`
5. Collect training data
6. Train model

---

## Next Steps

Once your model is trained:
- Adjust idle detection sensitivity in `main.py` if needed
- Replace placeholder images with better ones
- Replace placeholder sounds with actual sound effects
- Collect more training data to improve accuracy

Happy emoting! 🎮
