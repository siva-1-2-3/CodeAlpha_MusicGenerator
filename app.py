import streamlit as st
from music21 import note, stream
import pygame
import time
import random

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="Music Genre Generator",
    page_icon="🎶",
    layout="centered"
)

# ---------------- UI Title ----------------
st.markdown(
    "<h1 style='text-align:center;'>🎵 Music Genre Generator</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;color:gray;'>Generate and play Pop, Jazz, or Classical music</p>",
    unsafe_allow_html=True
)

st.divider()

# ---------------- Music Generators ----------------
def pop_music():
    notes = ["C4", "E4", "G4", "A4", "G4", "E4", "C4"]
    melody = stream.Stream()
    for n in notes:
        melody.append(note.Note(n, quarterLength=1))
    return melody

def jazz_music():
    notes = ["C4", "Eb4", "G4", "Bb4", "A4", "G4"]
    melody = stream.Stream()
    for n in notes:
        melody.append(note.Note(n, quarterLength=random.choice([0.5, 1])))
    return melody

def classical_music():
    notes = ["C4", "D4", "E4", "F4", "G4", "A4", "G4", "F4", "E4", "D4", "C4"]
    melody = stream.Stream()
    for n in notes:
        melody.append(note.Note(n, quarterLength=1))
    return melody

# ---------------- Genre Selection ----------------
genre = st.selectbox(
    "🎼 Select Music Genre",
    ["Pop", "Jazz", "Classical"]
)

# ---------------- Play Button ----------------
if st.button("▶ Generate & Play Music"):
    if genre == "Pop":
        music = pop_music()
    elif genre == "Jazz":
        music = jazz_music()
    else:
        music = classical_music()

    midi_file = "music.mid"
    music.write("midi", midi_file)

    pygame.mixer.init()
    pygame.mixer.music.load(midi_file)
    pygame.mixer.music.play()

    st.success(f"🎶 {genre} music is playing!")

    time.sleep(1)

# ---------------- Footer ----------------
st.divider()
st.markdown(
    "<p style='text-align:center;color:gray;'>Internship Project – Music Generation System 🎓</p>",
    unsafe_allow_html=True
)
