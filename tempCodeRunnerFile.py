from tracker.tracker import Tracker
from utils import read_video, save_video

def main():
    # Read Video
    print("Reading video... please wait.")
    video_frames = read_video(r"C:\football_analysis\input_videos\08fd33_4.mp4")
    
    # Save video
    print("Saving video...")
    save_video(video_frames, r"output_video\output_video.avi")
    print("Process Complete!")


   # Initialize Tracker
    tracker = Tracker('models/best.pt')

    tracks = tracker.get_object_tracks(video_frames,
                                       read_from_stub=True,
                                       stub_path='stubs/track_stubs.pkl')
    # Get object positions 
    tracker.add_position_to_tracks(tracks)
# THIS PART MUST BE AT THE VERY LEFT (NO INDENTATION)
if __name__ == '__main__':
    main()