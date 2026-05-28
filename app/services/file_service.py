import os
import subprocess
import json
from werkzeug.utils import secure_filename
from config import Config


def is_allowed_file(filename: str) -> bool:
    if '.' not in filename:
        return False

    extension = filename.rsplit('.', 1)[1].lower()
    return extension in Config.ALLOWED_EXTENSIONS


def save_uploaded_file(file_obj) -> str:
    if not file_obj or not is_allowed_file(file_obj.filename):
        raise ValueError("Invalid file or file type not allowed.")

    os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)

    filename = secure_filename(file_obj.filename)
    filepath = os.path.join(Config.UPLOAD_FOLDER, filename)
    file_obj.save(filepath)

    return filepath


def delete_file(filepath: str) -> None:
    if os.path.exists(filepath):
        os.remove(filepath)


def check_media_duration(filepath: str) -> None:
    try:
        cmd = [
            "ffprobe", "-v", "quiet", "-print_format", "json",
            "-show_format", filepath
        ]
        # Explicitly enforce UTF-8 decoding and safely replace bad characters
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace"
        )
        info = json.loads(result.stdout)

        duration_seconds = float(info['format']['duration'])
        duration_minutes = duration_seconds / 60.0

        if duration_minutes > Config.MAX_DURATION_MINUTES:
            raise ValueError(
                f"Media duration ({duration_minutes:.1f} mins) exceeds the {Config.MAX_DURATION_MINUTES}-minute limit.")

    except (json.JSONDecodeError, KeyError):
        raise ValueError(
            "Could not analyze the media file. It might be corrupted or lack an audio track.")
