---
name: local-mobile-testers
description: Run persona-driven AI mobile app testing locally on an Android emulator using ARTEMIS. Use when the user asks to test an Android app with personas (e.g., anna, malik, grace, layla, budi) in local-mobile-testers.
---

# Local Mobile Agent Testers (Antigravity + ARTEMIS)

Run exploratory mobile testing locally on an Android emulator by combining `personas.json`, `AGENT_BRIEF.md`, `adb` device configuration scripts, and ARTEMIS (`mobile_run_task`).

## Workflow

1. **Check Device / Emulator**:
   - Run `adb devices -l` (or `mobile_diagnose` if needed) to verify an Android emulator or device is connected and authorized.
   - If multiple devices are connected, ask the user which `device_serial` to target.

2. **Identify Target App & Personas**:
   - Ask the user for the target Android package ID (e.g., `com.example.app`) or APK path (install via `adb install -r <apk>` if provided).
   - Read `personas.json` and confirm which personas to run (default: `anna`, `malik`, `grace`, or all).

3. **Create Run Directory**:
   - Create `runs/<YYYYMMDD-HHMMSS>/` to store reports.

4. **Execute Each Persona Sequentially**:
   For each selected persona:
   a. **Apply device settings**:
      ```bash
      python3 scripts/apply_persona.py <persona_id> --app-id <app_id> [--serial <serial>]
      ```
   b. **Run ARTEMIS exploration**:
      - Call `mobile_run_task` with:
        - `device_serial`: target emulator serial
        - `model`: `"pro"` (recommended for exploratory testing and structured reporting)
        - `task`: Combine `AGENT_BRIEF.md` with the persona's `profile`, `goal`, `locale`, and target `app_id`.
   c. **Save report**:
      - Write the structured findings from ARTEMIS into `runs/<YYYYMMDD-HHMMSS>/<persona_id>.md`.

5. **Reset & Summarize**:
   - Reset emulator settings back to default:
     ```bash
     python3 scripts/reset_persona.py [--serial <serial>]
     ```
   - Merge all persona reports into `SUMMARY.md`:
     ```bash
     python3 scripts/summarize.py runs/<YYYYMMDD-HHMMSS>
     ```
   - Present the summary and key bugs found to the user.
