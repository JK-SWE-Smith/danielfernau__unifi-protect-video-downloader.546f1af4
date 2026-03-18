import logging
import time

from datetime import datetime
from datetime import timezone
from os import path
from typing import Any

from protect_archiver.dataclasses import Camera
from protect_archiver.downloader.download_file import download_file
from protect_archiver.utils import build_download_dir
from protect_archiver.utils import calculate_intervals
from protect_archiver.utils import make_camera_name_fs_safe


def download_footage(client: Any, start: datetime, end: datetime, camera:
    Camera, disable_alignment: bool=False, disable_splitting: bool=False
    ) ->None:
    """TODO: Implement this function"""
    # Make camera name safe for filesystem
    camera_name = make_camera_name_fs_safe(camera.name)
    
    # Build download directory
    download_dir = build_download_dir(camera_name)
    
    # Calculate intervals for downloading
    intervals = calculate_intervals(start, end, disable_alignment)
    
    # Download footage for each interval
    for interval_start, interval_end in intervals:
        download_file(client, interval_start, interval_end, camera, download_dir)
