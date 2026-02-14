
import os
import uuid
# from dotenv import load_dotenv
from elevenlabs import VoiceSettings
from elevenlabs.client import ElevenLabs
from config import ELEVENLABS_API_KEY

# load_dotenv()

elevenlabs = ElevenLabs(
    api_key=ELEVENLABS_API_KEY,
)


def text_to_speech_file(text: str, folder: str) -> str:
    # 1. Standardize path to match your main script (user_uploads)
    target_dir = os.path.join("user_uploads", folder)
    os.makedirs(target_dir, exist_ok=True)
    save_file_path = os.path.join(target_dir, "audio.mp3")

    print(f"Attempting TTS for: {folder}...")

    try:
        response = elevenlabs.text_to_speech.convert(
            voice_id="pNInz6obpgDQGcFmaJgB",
            output_format="mp3_22050_32",
            text=text,
            model_id="eleven_turbo_v2_5",
            voice_settings=VoiceSettings(
                稳定性=0.0,
                similarity_boost=1.0,
                style=0.0,
                use_speaker_boost=True,
            ),
        )

        # 2. Write the file
        with open(save_file_path, "wb") as f:
            for chunk in response:
                if chunk:
                    f.write(chunk)
        
        # 3. Verify file was actually created and has content
        if os.path.exists(save_file_path) and os.path.getsize(save_file_path) > 0:
            print(f"Success! Saved to: {save_file_path}")
            return save_file_path
        else:
            print("Error: Audio file was created but is empty.")
            return ""

    except Exception as e:
        print(f"ElevenLabs API Error: {e}")
        return ""

# text_to_speech_file("Camay How are you?", "6fbee5da-076a-11f1-b589-346f249b4094")

