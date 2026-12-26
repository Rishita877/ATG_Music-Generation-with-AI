
import music21
import os

dataset_path = "dataset"

if os.path.exists(dataset_path):

    print("Dataset folder found!")

    midi_files = []

    for root, dirs, files in os.walk(dataset_path):
        for file in files:

            if file.endswith((".mid", ".midi")):
                midi_files.append(os.path.join(root, file))

    print("Total MIDI files found:", len(midi_files))

    if midi_files:

        song = music21.converter.parse(midi_files[0])

        print("\nFirst MIDI file:", midi_files[0])

        print("\nMusic information:")
        print(song.analyze("key"))

    else:
        print("No MIDI files found inside dataset folder.")

else:
    print("Dataset folder not found!")
