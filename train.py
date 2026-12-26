
import numpy as np
import pickle
import tensorflow as tf

from keras.models import Sequential
from keras.layers import Embedding, LSTM, Dense, Dropout
from keras.callbacks import EarlyStopping

# Step 1: Load preprocessed music data
with open("notes.pkl", "rb") as file:
    all_sequences = pickle.load(file)

print("Music data loaded!")
print("Total sequences:", len(all_sequences))

# Step 2: Create a vocabulary of unique notes
unique_notes = sorted(set(
    note
    for sequence in all_sequences
    for note in sequence
))

note_to_int = {note: i for i, note in enumerate(unique_notes)}
int_to_note = {i: note for note, i in note_to_int.items()}

vocab_size = len(unique_notes)

print("Unique notes:", vocab_size)

# Step 3: Prepare input and output sequences
sequence_length = 50
X = []
y = []

for sequence in all_sequences:

    # Convert notes into integer IDs
    encoded = [note_to_int[note] for note in sequence]

    # Create sliding windows
    for i in range(0, len(encoded) - sequence_length, 5):

        input_seq = encoded[i:i + sequence_length]
        output_note = encoded[i + sequence_length]

        X.append(input_seq)
        y.append(output_note)

# Convert to NumPy arrays
X = np.array(X, dtype=np.int32)
y = np.array(y, dtype=np.int32)

print("Input shape:", X.shape)
print("Output shape:", y.shape)

# Step 4: Build the LSTM model
model = Sequential([
    tf.keras.Input(shape=(sequence_length,)),

    Embedding(
        input_dim=vocab_size,
        output_dim=64
    ),

    LSTM(128, return_sequences=True),

    Dropout(0.3),

    LSTM(128),

    Dropout(0.3),

    Dense(vocab_size, activation="softmax")
])

# Step 5: Compile the model
model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

# Display model architecture
model.summary()

# Step 6: Stop training if validation loss stops improving
early_stop = EarlyStopping(
    monitor="val_loss",
    patience=3,
    restore_best_weights=True
)

# Step 7: Train the model
history = model.fit(
    X,
    y,
    epochs=20,
    batch_size=128,
    validation_split=0.1,
    callbacks=[early_stop],
    shuffle=True
)

# Step 8: Save the trained model
model.save("music_model.keras")

# Save note mappings for music generation
with open("note_mapping.pkl", "wb") as file:
    pickle.dump(
        (note_to_int, int_to_note),
        file
    )

print("\nTraining completed!")
print("Model saved as music_model.keras")
print("Note mappings saved as note_mapping.pkl")
