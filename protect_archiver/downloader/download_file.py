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
    exit_code = 1
    retry_delay = max(client.download_wait, 3)
    uri = f"{client.session.authority}{client.session.base_path}{query}"

    # skip downloading files that already exist on disk if argument --skip-existing-files is present
    # TODO(dcramer): sanity check on filesize would be valuable here
    if bool(client.skip_existing_files) and os.path.exists(filename):
        logging.info(
            f"File {filename} already exists on disk and argument '--skip-existing-files' "
            "is present - skipping download \n"
        )
        client.files_skipped += 1
        return  # skip the download

    if not client.ignore_failed_downloads:
        logging.info(
            "To skip failed downloads and continue with next file, add argument"
            " '--ignore-failed-downloads'"
        )
        print_download_stats(client)
        raise ProtectError(exit_code)
    else:
        logging.info(
            "Argument '--ignore-failed-downloads' is present, continue downloading files..."
        )
        client.files_skipped += 1
