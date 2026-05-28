from flask import Blueprint, request, jsonify, render_template
from app.services.file_service import save_uploaded_file, delete_file, check_media_duration
from app.services.transcription_service import TranscriptionService

main_bp = Blueprint('main', __name__)
transcription_service = TranscriptionService()


@main_bp.route('/')
def index():
    return render_template('index.html')


@main_bp.route('/api/transcribe', methods=['POST'])
def handle_transcription():
    if 'audio_file' not in request.files:
        return jsonify({"error": "No audio file provided in request"}), 400

    file_obj = request.files['audio_file']

    if file_obj.filename == '':
        return jsonify({"error": "Empty filename provided"}), 400

    try:
        filepath = save_uploaded_file(file_obj)
        check_media_duration(filepath)

        transcription_result = transcription_service.transcribe(filepath)
        delete_file(filepath)

        return jsonify({
            "transcription": transcription_result["text"].strip(),
            "full_data": transcription_result
        }), 200

    except ValueError as e:
        if 'filepath' in locals():
            delete_file(filepath)
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        if 'filepath' in locals():
            delete_file(filepath)
        return jsonify({"error": f"Internal server error: {str(e)}"}), 500
