import subprocess
import json
import sys
import time
import urllib.request

HOOK_SCRIPT = "D:/桌宠/hook_script.py"
HEALTH_URL = "http://127.0.0.1:19999/health"

TEST_PAYLOADS = [
    {
        "hook_event_name": "PermissionRequest",
        "tool_name": "Bash",
        "tool_input": {"command": "rm -rf /important/data"},
    },
    {
        "hook_event_name": "PermissionRequest",
        "tool_name": "Write",
        "tool_input": {"file_path": "/etc/config.ini"},
    },
    {
        "hook_event_name": "PermissionRequest",
        "tool_name": "WebFetch",
        "tool_input": {"url": "https://example.com/api/delete"},
    },
]


def check_health():
    try:
        with urllib.request.urlopen(HEALTH_URL, timeout=2) as resp:
            data = json.loads(resp.read())
            print(f"Server health: {json.dumps(data)}")
            return True
    except Exception:
        print("ERROR: Desktop pet server is not running!")
        print("Start it first: python D:/桌宠/main.py")
        return False


def test_single(payload):
    proc = subprocess.run(
        [sys.executable, HOOK_SCRIPT],
        input=json.dumps(payload),
        capture_output=True,
        text=True,
        timeout=310,
    )
    return json.loads(proc.stdout.strip())


def main():
    print("=== Desktop Pet Hook Test Harness ===\n")

    if not check_health():
        sys.exit(1)

    for i, payload in enumerate(TEST_PAYLOADS):
        print(f"--- Test {i + 1}: {payload['tool_name']} ---")
        print(f"  Payload:  {json.dumps(payload, indent=2)}")

        result = test_single(payload)
        print(f"  Decision: {result.get('permissionDecision')}")
        print()

    print("All tests completed.")


if __name__ == "__main__":
    main()
