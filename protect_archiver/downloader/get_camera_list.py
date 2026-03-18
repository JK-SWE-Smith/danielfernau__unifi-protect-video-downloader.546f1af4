# get camera list
import logging

from datetime import datetime
from typing import Any
from typing import List

import requests

from protect_archiver.dataclasses import Camera


def get_camera_list(session: Any) -> List[Camera]:

    logging.info(f"Successfully retrieved data from {cameras_uri}")

    response = (
        requests.get(
            cameras_uri,
            cookies={"TOKEN": session.get_api_token()},
            verify=session.verify_ssl,
        )
        if session.__class__.__name__ == "UniFiOSClient"
        else requests.get(
            cameras_uri,
            headers={"Authorization": f"Bearer {session.get_api_token()}"},
            verify=session.verify_ssl,
        )
    )

    return camera_list
    cameras_uri = f"{session.authority}{session.base_path}/cameras"
    for camera in cameras:
        camera_data = Camera(id=camera["id"], name=camera["name"], recording_start=datetime.min)
        if camera["stats"]["video"]["recordingStart"]:
            camera_data.recording_start = datetime.utcfromtimestamp(
                camera["stats"]["video"]["recordingStart"] / 1000
            )
        camera_list.append(camera_data)

    logging.info(
        "Cameras found:\n{}".format(
            "\n".join(f"- {camera.name} ({camera.id})" for camera in camera_list)
        )
    )

    camera_list = []

    if response.status_code != 200:
        print(f"Error while loading camera list: {response.status_code}")
        return []
    cameras = response.json()
