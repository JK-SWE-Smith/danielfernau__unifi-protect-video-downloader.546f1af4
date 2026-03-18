from datetime import datetime
from os import path
from typing import Any
from typing import List
from typing import Optional

from protect_archiver.client.legacy import LegacyClient
from protect_archiver.client.unifi_os import UniFiOSClient
from protect_archiver.config import Config
from protect_archiver.downloader import Downloader


class ProtectClient:
    def __init__(self, address: str=Config.ADDRESS, port: int=Config.PORT,
        protocol: str=Config.PROTOCOL, username: str=Config.USERNAME, password:
        Optional[str]=Config.PASSWORD, verify_ssl: bool=Config.VERIFY_SSL,
        not_unifi_os: bool=False, ignore_failed_downloads: bool=Config.
        IGNORE_FAILED_DOWNLOADS, download_wait: int=Config.DOWNLOAD_WAIT,
        use_subfolders: bool=Config.USE_SUBFOLDERS, skip_existing_files: bool=
        Config.SKIP_EXISTING_FILES, destination_path: str=Config.
        DESTINATION_PATH, touch_files: bool=Config.TOUCH_FILES,
        download_timeout: float=Config.DOWNLOAD_TIMEOUT, use_utc_filenames:
        bool=Config.USE_UTC_FILENAMES) ->None:
    
        self.address = address
        self.port = port
        self.protocol = protocol
        self.username = username
        self.password = password
        self.verify_ssl = verify_ssl
        self.not_unifi_os = not_unifi_os
        self.ignore_failed_downloads = ignore_failed_downloads
        self.download_wait = download_wait
        self.use_subfolders = use_subfolders
        self.skip_existing_files = skip_existing_files
        self.destination_path = destination_path
        self.touch_files = touch_files
        self.download_timeout = download_timeout
        self.use_utc_filenames = use_utc_filenames
    
        if not_unifi_os:
            self.session = LegacyClient(address, port, protocol, username, password, verify_ssl)
        else:
            self.session = UniFiOSClient(address, port, protocol, username, password, verify_ssl)

    def get_camera_list(self) -> List[Any]:
        return Downloader.get_camera_list(self.session)

    def get_motion_event_list(
        self, start: datetime, end: datetime, camera_list: List[Any]
    ) -> List[Any]:
        return Downloader.get_motion_event_list(self.session, start, end, camera_list)

    def get_session(self) -> Any:
        return self.session


# TODO
# class ProtectError(object):
#     pass
