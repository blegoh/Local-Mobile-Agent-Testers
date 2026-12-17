#!/usr/bin/env python3
"""Apply a persona's device settings (font scale, theme) to a local Android emulator via adb."""

import argparse
import json
import subprocess
import sys
from pathlib import Path


def run_adb(serial: str | None, *args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    cmd = ["adb"]
    if serial:
        cmd.extend(["-s", serial])
    cmd.extend(args)
    return subprocess.run(cmd, check=check, text=True, capture_output=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Apply persona settings to Android emulator.")
    parser.add_argument("persona_id", help="Persona ID from personas.json")
    parser.add_argument("--serial", help="ADB device serial (optional if only one device)", default=None)
    parser.add_argument("--app-id", help="Target Android package ID for per-app locale (Android 13+)", default=None)
    parser.add_argument(
        "--personas",
        default=str(Path(__file__).resolve().parent.parent / "personas.json"),
        help="Path to personas.json",
    )
    args = parser.parse_args()

    personas = json.loads(Path(args.personas).read_text(encoding="utf-8"))
    persona = next((p for p in personas if p["id"] == args.persona_id), None)
    if not persona:
        print(f"Error: Persona '{args.persona_id}' not found.", file=sys.stderr)
        sys.exit(1)

    device = persona.get("device", {})
    font_scale = device.get("font_scale", 1.0)
    theme = device.get("theme", "light")
    locale = persona.get("locale")

    print(f"Applying persona '{persona['id']}' (font_scale={font_scale}, theme={theme}, locale={locale})...")
    run_adb(args.serial, "shell", "settings", "put", "system", "font_scale", str(font_scale))

    night_mode = "yes" if theme == "dark" else "no"
    run_adb(args.serial, "shell", "cmd", "uimode", "night", night_mode)

    if locale and args.app_id:
        res = run_adb(
            args.serial,
            "shell",
            "cmd",
            "locale",
            "set-app-locales",
            args.app_id,
            "--locales",
            locale,
            check=False,
        )
        if res.returncode != 0:
            print(f"Warning: Could not set app locale '{locale}' for {args.app_id}: {res.stderr.strip()}", file=sys.stderr)
    elif locale:
        print("Note: Pass --app-id <package> to also apply per-app locale on Android 13+.")

    print("Done.")


if __name__ == "__main__":
    main()
