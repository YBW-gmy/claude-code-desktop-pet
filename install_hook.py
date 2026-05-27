import json
import shutil
from pathlib import Path

HOOK_COMMAND = (
    "C:/Users/32598/AppData/Local/Programs/Python/Python39/python.exe "
    "D:/桌宠/hook_script.py"
)

SETTINGS_PATH = Path.home() / ".claude" / "settings.local.json"


def hook_exists(settings: dict, event_name: str) -> bool:
    existing = settings.get("hooks", {}).get(event_name, [])
    for entry in existing:
        for hook in entry.get("hooks", []):
            if hook.get("command") == HOOK_COMMAND:
                return True
    return False


def install():
    if not SETTINGS_PATH.exists():
        print(f"ERROR: {SETTINGS_PATH} not found")
        return

    with open(SETTINGS_PATH, "r", encoding="utf-8") as f:
        settings = json.load(f)

    settings.setdefault("hooks", {})

    # Backup
    backup_path = SETTINGS_PATH.with_name("settings.local.json.bak")
    shutil.copy(SETTINGS_PATH, backup_path)

    installed_any = False

    # PermissionRequest hook
    if not hook_exists(settings, "PermissionRequest"):
        permission_hook = {
            "matcher": "",
            "hooks": [{"type": "command", "command": HOOK_COMMAND}],
        }
        settings["hooks"]["PermissionRequest"] = [permission_hook]
        print("PermissionRequest hook installed.")
        installed_any = True
    else:
        print("PermissionRequest hook already installed. Skipping.")

    # PreToolUse hook for AskUserQuestion
    if not hook_exists(settings, "PreToolUse"):
        pretool_hook = {
            "matcher": "AskUserQuestion",
            "hooks": [{"type": "command", "command": HOOK_COMMAND}],
        }
        existing_pretool = settings["hooks"].get("PreToolUse", [])
        existing_pretool.append(pretool_hook)
        settings["hooks"]["PreToolUse"] = existing_pretool
        print("PreToolUse hook installed.")
        installed_any = True
    else:
        print("PreToolUse hook already installed. Skipping.")

    if not installed_any:
        print("All hooks already installed. Nothing to do.")
        return

    with open(SETTINGS_PATH, "w", encoding="utf-8") as f:
        json.dump(settings, f, indent=2, ensure_ascii=False)

    print(f"Hook(s) installed. Backup saved to {backup_path}")


if __name__ == "__main__":
    install()
