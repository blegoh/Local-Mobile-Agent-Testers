#!/usr/bin/env python3
"""Reset Android emulator display settings back to default (font_scale=1.0, light mode)."""

import argparse
import subprocess


def run_adb(serial: str | None, *args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    cmd = ["adb"]
    if serial:
        cmd.extend(["-s", serial])
    cmd.extend(args)
    return subprocess.run(cmd, check=check, text=True, capture_output=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Reset Android emulator settings to default.")
    parser.add_argument("--serial", help="ADB device serial (optional)", default=None)
    parser.add_argument("--app-id", help="Target Android package ID to reset per-app locale", default=None)
    args = parser.parse_args()

    print("Resetting emulator to default (font_scale=1.0, theme=light)...")
    run_adb(args.serial, "shell", "settings", "put", "system", "font_scale", "1.0")
    run_adb(args.serial, "shell", "cmd", "uimode", "night", "no")
    if args.app_id:
        run_adb(args.serial, "shell", "cmd", "locale", "set-app-locales", args.app_id, "--locales", "en-US", check=False)
    print("Done.")


if __name__ == "__main__":
    main()
