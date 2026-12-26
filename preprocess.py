
import pretty_midi
import os
import pickle

# Dataset folder
dataset_path = "dataset"

# Maximum number of MIDI files to process
MAX_FILES = 150

all_sequences = []

# Find MIDI files
midi_files = []

for root, dirs, files in os.walk(dataset_path):
    for file in files:
        if file.endswith((".mid", ".midi")):
            midi_files.append(os.path.join(root, file))

# Sort files
midi_files.sort()

# Select only the first 150 files
midi_files = midi_files[:MAX_FILES]

print("Files selected:", len(midi_files))

# Process MIDI files
for index, file_path in enumerate(midi_files):

    try:
        # Read MIDI file
        midi_data = pretty_midi.PrettyMIDI(file_path)

        note_sequence = []

        # Extract notes from instruments
        for instrument in midi_data.instruments:

            for note in instrument.notes:
                note_sequence.append(
                    (note.start, note.pitch)
                )

        # Sort notes according to their starting time
        note_sequence.sort(key=lambda x: x[0])

        # Keep only pitch numbers
        pitches = [pitch for start, pitch in note_sequence]

        if len(pitches) >= 50:
            all_sequences.append(pitches)

        # Display progress
        if (index + 1) % 10 == 0:
            print(f"Processed {index + 1}/{len(midi_files)} files")

    except Exception as e:
        print("Error:", file_path, e)

# Save processed data
with open("notes.pkl", "wb") as file:
    pickle.dump(all_sequences, file)

print("\nPreprocessing completed!")
print("Usable sequences:", len(all_sequences))
print("Saved as notes.pkl")
