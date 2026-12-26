
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pathlib import Path
import subprocess
import sys

app = FastAPI(title="AI Music Generation API")

BASE_DIR = Path(__file__).resolve().parent
GENERATED_DIR = BASE_DIR / "generated"

@app.get("/")
def home():
    return {
        "message": "AI Music Generation API is running!",
        "endpoints": {
            "generate_audio": "/generate",
            "generate_midi": "/generate-midi",
            "documentation": "/docs"
        }
    }

@app.get("/generate")
def generate_audio():
    try:
        subprocess.run(
            [sys.executable, "generate.py"],
            cwd=BASE_DIR,
            check=True,
            timeout=300
        )

        subprocess.run(
            [sys.executable, "convert_audio.py"],
            cwd=BASE_DIR,
            check=True,
            timeout=300
        )

        audio_path = GENERATED_DIR / "generated_music.wav"

        if not audio_path.exists():
            raise HTTPException(
                status_code=500,
                detail="Audio file was not created."
            )

        return FileResponse(
            path=audio_path,
            media_type="audio/wav",
            filename="generated_music.wav"
        )

    except subprocess.TimeoutExpired:
        raise HTTPException(
            status_code=504,
            detail="Music generation took too long."
        )
    except subprocess.CalledProcessError as e:
        raise HTTPException(
            status_code=500,
            detail=f"Music generation failed: {e}"
        )

@app.get("/generate-midi")
def generate_midi():
    try:
        subprocess.run(
            [sys.executable, "generate.py"],
            cwd=BASE_DIR,
            check=True,
            timeout=300
        )

        midi_path = GENERATED_DIR / "generated_music.mid"

        if not midi_path.exists():
            raise HTTPException(
                status_code=500,
                detail="MIDI file was not created."
            )

        return FileResponse(
            path=midi_path,
            media_type="audio/midi",
            filename="generated_music.mid"
        )

    except subprocess.TimeoutExpired:
        raise HTTPException(
            status_code=504,
            detail="Music generation took too long."
        )
    except subprocess.CalledProcessError as e:
        raise HTTPException(
            status_code=500,
            detail=f"MIDI generation failed: {e}"
        )
