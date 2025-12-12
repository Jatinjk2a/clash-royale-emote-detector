# Pose Reference Guide

This guide shows you exactly how to perform each emote for training.

## 🎭 The 8 Emotes

### 0️⃣ Laughing
**Description:** Hands on waist, mouth wide open
**Key Points:**
- Both hands on your hips/waist
- Elbows pointing outward
- Head tilted back slightly
- Mouth open (simulate laughing)
**Body Position:** Standing upright, confident stance

---

### 1️⃣ Yawning
**Description:** Hands over mouth
**Key Points:**
- One or both hands covering mouth
- Mouth open behind hands
- Can tilt head slightly
**Body Position:** Relaxed, slightly slouched

---

### 2️⃣ Crying
**Description:** Hands covering face
**Key Points:**
- Both hands covering face/eyes
- Hands higher than yawning (at eye level)
- Head can be tilted down
**Body Position:** Shoulders slightly hunched

---

### 3️⃣ Taunting
**Description:** Balled fists close to face
**Key Points:**
- Both hands in fists
- Fists near face/chin area
- Elbows bent, arms up
- Aggressive stance
**Body Position:** Leaning forward slightly, confrontational

---

### 4️⃣ Angry (NEW)
**Description:** Arms crossed, fists clenched
**Key Points:**
- Arms crossed over chest
- Hands in fists
- Tight, closed posture
- Stern expression
**Body Position:** Standing firm, defensive stance

---

### 5️⃣ Celebrating (NEW)
**Description:** Arms raised up in victory
**Key Points:**
- Both arms raised high above head
- Hands open or in fists (victory pose)
- Can be in a "Y" shape
- Energetic!
**Body Position:** Standing tall, triumphant

---

### 6️⃣ Confused (NEW)
**Description:** Hand on head, scratching
**Key Points:**
- One hand on top of head or side of head
- Can be scratching motion
- Other arm relaxed or on hip
- Puzzled expression
**Body Position:** Slightly tilted, uncertain stance

---

### 7️⃣ Thumbs Up (NEW)
**Description:** Thumb raised in approval
**Key Points:**
- One arm extended forward or to side
- Thumb pointing up
- Other fingers curled
- Other hand relaxed or on hip
**Body Position:** Confident, positive stance

---

## 💡 Tips for Good Training Data

### Make Poses Distinct
Each pose should be clearly different from the others:
- **Laughing** vs **Yawning**: Laughing has hands on waist, yawning has hands on mouth
- **Crying** vs **Yawning**: Crying covers eyes, yawning covers mouth
- **Angry** vs **Taunting**: Angry has arms crossed, taunting has fists near face
- **Celebrating** vs **Thumbs Up**: Celebrating has both arms up, thumbs up has one arm

### Camera Setup
- **Distance:** Stand 3-6 feet from camera
- **Framing:** Full body should be visible (head to knees minimum)
- **Lighting:** Face the light source, avoid backlighting
- **Background:** Plain background works best

### During Collection
- **Hold Steady:** Keep the pose consistent for all 100 samples
- **Don't Rush:** Let the system collect automatically
- **Variations:** After collecting 100, you can collect more with slight variations:
  - Different angles (turn slightly left/right)
  - Different distances (closer/farther)
  - Different arm positions (slight variations)

### Common Mistakes
❌ **Too close to camera** - Body parts cut off
❌ **Moving too much** - Blurry or inconsistent samples
❌ **Similar poses** - Model can't distinguish them
❌ **Poor lighting** - Landmarks not detected well
❌ **Partial body** - Missing important pose information

✅ **Good distance** - Full body visible
✅ **Hold steady** - Clear, consistent samples
✅ **Distinct poses** - Easy to tell apart
✅ **Good lighting** - Clear landmark detection
✅ **Full body** - All pose information captured

---

## 🎯 Training Strategy

### Quick Training (30 minutes)
Collect 100 samples per pose for all 8 poses = 800 total samples
- Good for testing and basic functionality
- Accuracy: ~70-80%

### Standard Training (1 hour)
Collect 200 samples per pose for all 8 poses = 1600 total samples
- Good for regular use
- Accuracy: ~80-90%

### Advanced Training (2+ hours)
Collect 300+ samples per pose with variations = 2400+ total samples
- Best accuracy and robustness
- Accuracy: ~90-95%

### Focused Training
Only train the poses you actually want to use:
- Example: Just train 4 original poses (400 samples, 15 minutes)
- Example: Train 6 favorite poses (600 samples, 20 minutes)

---

## 📸 Visual Checklist

Before starting collection for each pose:

- [ ] Camera can see my full body
- [ ] Lighting is good (can see my face clearly)
- [ ] I know what the pose looks like
- [ ] I can hold this pose for 30 seconds
- [ ] This pose looks different from the others
- [ ] Background is clear (not too cluttered)

During collection:

- [ ] Green circle is showing (collecting)
- [ ] Counter is increasing (0/100 → 100/100)
- [ ] I'm holding the pose steady
- [ ] Not moving around too much

After collection:

- [ ] Collected 100+ samples for this pose
- [ ] Ready to move to next pose
- [ ] Saved data before quitting (press 's')

---

## 🔄 Re-training Tips

If your model isn't working well:

1. **Check data distribution** - Make sure each pose has similar number of samples
2. **Add more samples** - Load existing data ('l'), collect more, save ('s')
3. **Fix problematic poses** - If one pose isn't working, collect more data for just that pose
4. **Make poses more distinct** - Exaggerate the differences between similar poses
5. **Improve lighting** - Better lighting = better landmark detection = better training

---

Remember: The quality of your training data directly affects how well the detector works!
