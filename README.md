# 🎙️ Video & Audio Simple Transcriber

A lightweight, **locally-run** web application that transcribes audio and video files into text — privately, without sending your data to any external service. Powered by OpenAI's [Whisper](https://github.com/openai/whisper) model and served through a clean Flask web interface.

---

## 📌 Table of Contents

- [Why Use This?](#-why-use-this)
- [How It Works](#-how-it-works)
- [Supported Formats](#-supported-formats)
- [Requirements](#-requirements)
- [Installation](#-installation)
- [Running the App](#-running-the-app)
- [Usage](#-usage)
- [Limitations](#-limitations)

---

## 🤔 Why Use This?

Most transcription tools either cost money, require an internet connection, or upload your files to a remote server. This tool gives you:

- **Complete privacy** — files are processed entirely on your own machine and deleted immediately after transcription.
- **No subscriptions or API keys** — everything runs locally, for free.
- **Broad format support** — handles both audio and video files out of the box.
- **GPU acceleration** — if you have a CUDA-compatible GPU, transcription is significantly faster; it gracefully falls back to CPU if not.

This is ideal for transcribing meetings, lectures, interviews, podcasts, or any personal media without worrying about data privacy.

---

## ⚙️ How It Works

The application is built on three main layers:

**1. Flask Web Server (`app/`)**
A minimal Python web server handles file uploads from the browser, validates them, and coordinates the transcription pipeline. Routes are defined in `app/routes.py`, and the app factory lives in `app/__init__.py`.

**2. File Service (`app/services/file_service.py`)**
Before transcription begins, uploaded files are validated against an allowlist of extensions and checked for duration using `ffprobe` (part of FFmpeg). Files exceeding the 30-minute limit are rejected. Accepted files are saved temporarily to the `uploads/` folder and deleted immediately after transcription completes.

**3. Transcription Service (`app/services/transcription_service.py`)**
This is the core of the application. It uses **OpenAI Whisper** (`turbo` model) to perform speech-to-text transcription. On startup, the service automatically detects whether a CUDA-capable GPU is available and loads the model onto it — otherwise it falls back to the CPU. The `transcribe()` method returns both a plain text string and the full structured result (with timestamps and segments), both of which are returned to the browser.

```
Upload File → Validate (type + duration) → Whisper Transcription → Return Text + JSON → Delete File
```

The browser frontend (built with Bootstrap 5) lets you upload a file, watch the transcription happen, and download the result as `.txt` or `.json`.

---

## 📂 Supported Formats

| Type  | Extensions                                              |
| ----- | ------------------------------------------------------- |
| Audio | `.wav`, `.mp3`, `.ogg`, `.flac`, `.m4a`, `.aac`, `.wma` |
| Video | `.mp4`, `.mkv`, `.avi`, `.mov`, `.webm`                 |

**Max file size:** 500 MB  
**Max duration:** 30 minutes

---

## 🛠️ Requirements

Make sure the following are installed on your system before proceeding:

- **Python 3.9+** — [python.org](https://www.python.org/downloads/)
- **FFmpeg** (includes `ffprobe`) — [ffmpeg.org/download.html](https://ffmpeg.org/download.html)
- **pip** (comes with Python)
- _(Optional)_ A CUDA-compatible NVIDIA GPU for faster transcription

---

## 📦 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/mico005/Video-Audio-Simple-Transcriber.git
cd Video-Audio-Simple-Transcriber
```

### 2. Create and Activate a Virtual Environment

```bash
# Create
python -m venv venv

# Activate — Windows
venv\Scripts\activate

# Activate — macOS/Linux
source venv/bin/activate
```

### 3. Install PyTorch

Install PyTorch **before** the other requirements. Choose the right version for your setup:

#### ✅ With GPU (CUDA) — Recommended for speed

Visit the [PyTorch installation page](https://pytorch.org/get-started/locally/) and select your CUDA version to get the exact command. For example, for CUDA 12.1:

```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
```

> 💡 Not sure which CUDA version you have? Run `nvidia-smi` in your terminal and look at the top-right corner.

#### ✅ CPU Only — Works on any machine

```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
```

> ⚠️ CPU-only transcription is functional but noticeably slower, especially for longer files.

### 4. Install Remaining Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the App

```bash
python run.py
```

The server starts on `http://0.0.0.0:5000`. Open your browser and go to:

```
http://localhost:5000
```

> On the very first run, Whisper will automatically download the `turbo` model (~800 MB). This only happens once and is cached locally.

---

## 🖥️ Usage

1. Open `http://localhost:5000` in your browser.
2. Click **"Select Media File"** and choose an audio or video file.
3. Click **"Transcribe Locally"** and wait — processing time depends on file length and your hardware.
4. The transcribed text will appear in the result box once complete.
5. Use the **Download .TXT** or **Download .JSON** buttons to save the output.
   - `.txt` contains the plain transcription text.
   - `.json` contains the full Whisper output with timestamps and word-level segments.

---

## ⚠️ Limitations

- Files must be under **500 MB** and **30 minutes** in duration.
- Transcription accuracy depends on audio quality, background noise, and the language spoken. Whisper performs best on clear speech.
- The `turbo` model balances speed and accuracy well, but for the highest accuracy you can change it to `large` in `app/services/transcription_service.py` (requires more VRAM/RAM).
- The app is configured for local use. Do not expose it to the public internet without adding authentication.
