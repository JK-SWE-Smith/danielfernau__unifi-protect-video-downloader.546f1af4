# file downloader
import json
import logging
import os
import time

from typing import Any

import requests

from protect_archiver.errors import DownloadFailed
from protect_archiver.errors import ProtectError
from protect_archiver.utils import format_bytes
from protect_archiver.utils import print_download_stats


def download_file(client: Any, query: str, filename: str) -> None:
    """TODO: Implement this function"""
    try:
        # Make the request with streaming enabled
        response = client.get(query, stream=True)
        response.raise_for_status()
        
        # Get total size from headers if available
        total_size = int(response.headers.get('content-length', 0))
        
        # Ensure the directory exists
        os.makedirs(os.path.dirname(filename), exist_ok=True)
        
        # Download with progress tracking
        downloaded = 0
        with open(filename, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
                    downloaded += len(chunk)
                    print_download_stats(downloaded, total_size)
                    
    except Exception as e:
        raise DownloadFailed(f"Failed to download file: {e}")
