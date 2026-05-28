import os


class Config:
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')
    MAX_CONTENT_LENGTH = 1024 * 1024 * 1024

    ALLOWED_EXTENSIONS = {
        'wav', 'mp3', 'ogg', 'flac', 'm4a', 'aac', 'wma',
        'mp4', 'mkv', 'avi', 'mov', 'webm'
    }

    MAX_DURATION_MINUTES = 30
