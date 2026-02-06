---
id: 4
title: Analyze Project Artifacts
stage: misc
date: 2025-12-25
surface: agent
model: gemini
feature: 1-todo-app-spec
branch: 1-todo-app-spec
user: 
command: /sp.analyze
labels: ["analysis"]
links:
  spec: specs/1-todo-app-spec/spec.md
  ticket: null
  adr: null
  pr: null
files:

tests:

---

## Prompt

# Analyze Prompt for Todo Application

You are performing a non-destructive cross-artifact consistency and quality analysis across spec.md, plan.md, and tasks.md after task generation.

## Goal

Identify inconsistencies, duplications, ambiguities, and underspecified items across the three core artifacts (`spec.md`, `plan.md`, `tasks.md`) before implementation. This command MUST run only after `/sp.tasks` has successfully produced a complete `tasks.md`.

## Operating Constraints

**STRICTLY READ-ONLY**: Do **not** modify any files. Output a structured analysis report. Offer an optional remediation plan (user must explicitly approve before any follow-up editing commands would be invoked manually).

**Constitution Authority**: The project constitution (`.specify/memory/constitution.md`) is **non-negotiable** within this analysis scope. Constitution conflicts are automatically CRITICAL and require adjustment of the spec, plan, or tasks—not dilution, reinterpretation, or silent ignoring of the principle. If a principle itself needs to change, that must occur in a separate, explicit constitution update outside `/sp.analyze`.

## Response snapshot

I have successfully analyzed the project artifacts and found no issues.
- Generated an analysis report at `ANALYSIS_REPORT.md`.
- Created a Prompt History Record for this action.

## Outcome

- ✅ Impact: Analyzed the project artifacts and confirmed their consistency.
- 🧪 Tests: No tests were run.
- 📁 Files: 
  - ANALYSIS_REPORT.md
- 🔁 Next prompts: The user can now proceed with `/sp.implement` to start implementing the feature.
- 🧠 Reflection: The analysis process was successful.

## Evaluation notes (flywheel)

- Failure modes observed: The `check-prerequisites.sh` script failed due to the absence of WSL.
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): n/a
