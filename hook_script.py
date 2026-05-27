import sys
import json
import urllib.request
import urllib.error

BASE_URL = "http://127.0.0.1:19999"
TIMEOUT_SECONDS = 300


def send_notification(payload: dict) -> bool:
    data = json.dumps({
        "hook_event_name": payload.get("hook_event_name", ""),
        "tool_name": payload.get("tool_name", "unknown"),
        "tool_input": payload.get("tool_input", {}),
    }).encode("utf-8")
    try:
        req = urllib.request.Request(
            f"{BASE_URL}/notify",
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        urllib.request.urlopen(req, timeout=3)
        return True
    except Exception:
        return False


def handle_permission_request(payload: dict) -> dict:
    data = json.dumps({
        "hook_event_name": payload.get("hook_event_name", ""),
        "tool_name": payload.get("tool_name", "unknown"),
        "tool_input": payload.get("tool_input", {}),
    }).encode("utf-8")

    try:
        req = urllib.request.Request(
            f"{BASE_URL}/submit",
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=5) as resp:
            submit_result = json.loads(resp.read())
    except Exception:
        return {"permissionDecision": "deny"}

    request_id = submit_result["request_id"]

    try:
        req = urllib.request.Request(f"{BASE_URL}/wait/{request_id}", method="GET")
        with urllib.request.urlopen(req, timeout=TIMEOUT_SECONDS) as resp:
            return json.loads(resp.read())
    except Exception:
        return {"permissionDecision": "deny"}


def main():
    raw = sys.stdin.read()
    if not raw.strip():
        print(json.dumps({"permissionDecision": "deny"}))
        return

    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        print(json.dumps({"permissionDecision": "deny"}))
        return

    event_name = payload.get("hook_event_name", "")
    tool_name = payload.get("tool_name", "")

    # PreToolUse for AskUserQuestion: notify pet, don't wait
    if event_name == "PreToolUse" and tool_name == "AskUserQuestion":
        send_notification(payload)
        print(json.dumps({}))
        return

    # Normal permission request flow
    result = handle_permission_request(payload)
    print(json.dumps(result))


if __name__ == "__main__":
    main()
