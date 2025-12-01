from pyannote.audio import Pipeline

pipeline = Pipeline.from_pretrained("pyannote/speaker-diarization",
                                    use_auth_token="your_hf_token")

# Path to your audio file (must be mono WAV)
diarization = pipeline("your_audio.wav")

# Print segments with speakers
for turn, _, speaker in diarization.itertracks(yield_label=True):
    print(f"{turn.start:.1f}s - {turn.end:.1f}s: Speaker {speaker}")