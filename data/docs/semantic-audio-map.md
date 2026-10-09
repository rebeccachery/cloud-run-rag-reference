# Semantic Audio Map

**Problem:** voice memos are hard to organize into actionable structure.

**What was built:** a voice-to-graph pipeline using Whisper transcription and LLM structured outputs (GPT-4o-mini)
to convert speech into editable node-edge JSON, rendered on an interactive React Flow canvas for human-in-the-loop
refinement and persistence.

**Learned:** structured LLM outputs plus an interactive canvas make human-in-the-loop refinement practical —
letting a person nudge the graph the model produced is far more useful than a one-shot, uneditable result.

**Stack:** Next.js, TypeScript, React Flow, Whisper, GPT-4o-mini.
