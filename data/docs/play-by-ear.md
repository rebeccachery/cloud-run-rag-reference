# Play-by-Ear Music Instrument Tutor

**Problem:** learners need immediate feedback on pitch and rhythm without a teacher present.

**What was built:** an audio analysis pipeline for pitch tracking, melody alignment, and note-level scoring, using
pYIN pitch estimation and sequence alignment against a reference melody, with a Streamlit interface for live
feedback.

**Learned:** signal-processing choices — pitch-tracking algorithm, alignment tolerance — dominate perceived
feedback quality far more than UI polish does.

**Stack:** Python, Librosa, NumPy, SciPy, Streamlit.
