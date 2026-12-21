#!/usr/bin/env python3
"""Count photos and videos in a folder. Added by rqstudio.
Usage: python3 photo_folder_report.py /path/to/folder
"""
import collections, os, sys
PHOTO = {".jpg", ".jpeg", ".png", ".heic", ".webp", ".gif"}
VIDEO = {".mp4", ".mov", ".mkv", ".webm"}
def main(folder):
    counts = collections.Counter()
    for root, _, files in os.walk(folder):
        for name in files:
            ext = os.path.splitext(name)[1].lower()
            counts["photo" if ext in PHOTO else "video" if ext in VIDEO else "other"] += 1
    print(dict(counts))
if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
