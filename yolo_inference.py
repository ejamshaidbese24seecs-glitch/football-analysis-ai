from ultralytics import YOLO 
import os

# 1. Load the model
model = YOLO(r"C:\football_analysis\models\best.pt") 

# 2. Define the video path
video_path = r"C:\football_analysis\input_videos\08fd33_4.mp4"

# 3. Check if the video actually exists before running YOLO
if not os.path.exists(video_path):
    print(f"❌ ERROR: Cannot find the video at {video_path}")
    print("Please check if the 'input_videos' folder and the video file exist.")
else:
    print("✅ Video found! Starting YOLO processing (this might take a minute)...")
    
    # 4. Run prediction and FORCE the save location
    results = model.predict(
        source=video_path, 
        save=True, 
        project=r"C:\football_analysis\runs", # Forces it to create this main folder
        name="predict",                        # Creates a subfolder called 'predict'
        exist_ok=True                          # Overwrites if you run it multiple times
    )
    
    print("=====================================")
    print("✅ Processing complete! Look inside C:\\football_analysis\\runs\\predict")