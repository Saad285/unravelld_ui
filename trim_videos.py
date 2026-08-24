import subprocess
import os

src_dir = r"D:\unravelld designs\login_background_video"
dst_dir = r"D:\unravelld designs\unravelld-next\public\auth-videos"
os.makedirs(dst_dir, exist_ok=True)

videos = [
    "Static_camera_Animate_the_thr.mp4",
    "Static_camera_Animate_the_wov.mp4",
    "Static_camera_Subtly_animate (1).mp4",
    "Static_camera_Subtly_animate (2).mp4",
    "Static_camera_Subtly_animate (3).mp4",
    "Static_camera_Subtly_animate (4).mp4",
    "remove_her_bindi.mp4",
]

for i, v in enumerate(videos):
    src = os.path.join(src_dir, v)
    dst = os.path.join(dst_dir, f"bg_{i+1}.mp4")
    
    # Trim: skip first 1.5 seconds, copy rest
    cmd = [
        "ffmpeg", "-y",
        "-ss", "1.5",
        "-i", src,
        "-c", "copy",
        "-avoid_negative_ts", "make_zero",
        dst
    ]
    
    print(f"Trimming: {v} -> bg_{i+1}.mp4")
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"  ERROR: {result.stderr[:200]}")
    else:
        size = os.path.getsize(dst)
        print(f"  Done! Size: {size/1024:.0f} KB")

print("\nAll videos trimmed successfully!")
