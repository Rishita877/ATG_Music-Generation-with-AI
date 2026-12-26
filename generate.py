
import numpy as np
import pickle
import pretty_midi
import tensorflow as tf
import os

# Step 1: Load the trained model
model = tf.keras.models.load_model("music_model.keras")

print("Trained music model loaded successfully!")

# Step 2: Load note mappings
with open("note_mapping.pkl", "rb") as file:
    note_to_int, int_to_note = pickle.load(file)

print("Note mappings loaded successfully!")

# Step 3: Load original music sequences
with open("notes.pkl", "rb") as file:
    all_sequences = pickle.load(file)

# Step 4: Select a starting sequence
sequence_length = 50

valid_sequences = [
    seq for seq in all_sequences
    if len(seq) >= sequence_length
]

if not valid_sequences:
    raise ValueError("No suitable starting sequences found!")

seed_sequence = valid_sequences[0][-sequence_length:]

# Convert notes into integer IDs
pattern = [note_to_int[note] for note in seed_sequence]

print("Starting sequence prepared!")

# Step 5: Generate new notes
generated_notes = list(seed_sequence)

number_of_notes = 200
temperature = 1.0

for i in range(number_of_notes):

    # Prepare input for LSTM
    input_sequence = np.array([pattern], dtype=np.int32)

    # Predict next note probabilities
    prediction = model.predict(input_sequence, verbose=0)[0]

    # Apply temperature
    prediction = np.log(prediction + 1e-8) / temperature

    # Convert values into probabilities
    exp_predictions = np.exp(prediction - np.max(prediction))
    probabilities = exp_predictions / np.sum(exp_predictions)

    # Select next note
    next_index = np.random.choice(
        len(probabilities),
        p=probabilities
    )

    next_note = int_to_note[next_index]

    generated_notes.append(next_note)

    # Update input sequence
    pattern.append(next_index)
    pattern = pattern[-sequence_length:]

    if (i + 1) % 50 == 0:
        print(f"Generated {i + 1}/{number_of_notes} notes")

print("\nMusic generation completed!")

# Step 6: Convert generated notes into MIDI
midi = pretty_midi.PrettyMIDI()

# Create piano instrument
piano = pretty_midi.Instrument(program=0)

start_time = 0.0
note_duration = 0.35

for pitch in generated_notes:

    note = pretty_midi.Note(
        velocity=90,
        pitch=int(pitch),
        start=start_time,
        end=start_time + note_duration
    )

    piano.notes.append(note)

    start_time += 0.35

# Add piano to MIDI
midi.instruments.append(piano)

# Step 7: Save MIDI file
os.makedirs("generated", exist_ok=True)

output_file = "generated/generated_music.mid"

midi.write(output_file)

print("\nYour AI-generated music has been saved!")
print("File location:", output_file)
