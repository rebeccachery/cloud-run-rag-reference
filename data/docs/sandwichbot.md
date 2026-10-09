# SandwichBot

**Problem:** multi-step physical tasks are brittle when planning and control stay disconnected.

**What was built:** an autonomous robot, built in 48 hours, using a CrewAI multi-agent planner to decompose a
sandwich-making task and LeRobot policies for low-level manipulation control — 95% success across 30+ trials.

**Learned:** hardware forces you to respect failure modes that software demos can hide — a plan that looks correct
on paper still has to survive real grip slip, misalignment, and timing drift.

**Stack:** Python, CrewAI, Ollama, LeRobot, PyTorch, Computer Vision.
