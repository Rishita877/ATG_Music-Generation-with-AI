
import pretty_midi
import scipy.io.wavfile as wavfile
import numpy as np
import os

# Step 1: Load generated MIDI file
midi = pretty_midi.PrettyMIDI(
    "generated/generated_music.mid"
)

print("MIDI file loaded successfully!")

# Step 2: Convert MIDI into audio
audio = midi.synthesize(fs=22050)

# Step 3: Normalize audio
audio = audio / (np.max(np.abs(audio)) + 1e-8)

# Step 4: Convert audio into 16-bit format
audio = (audio * 32767).astype(np.int16)

# Step 5: Save WAV file
os.makedirs("generated", exist_ok=True)

wavfile.write(
    "generated/generated_music.wav",
    22050,
    audio
)

print("Audio conversion completed!")
print("WAV file saved successfully!")
