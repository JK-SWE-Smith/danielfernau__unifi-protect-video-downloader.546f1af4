# get camera list
import logging

from datetime import datetime
from typing import Any
from typing import List

import requests

from protect_archiver.dataclasses import Camera


def get_camera_list(session: Any) -> List[Camera]:
    """TODO: Implement this function"""
    response = session.get("api/cameras")
    response.raise_for_status()
    cameras_data = response.json()
    return [Camera(**camera) for camera in cameras_data]
