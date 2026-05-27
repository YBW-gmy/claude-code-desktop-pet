import sys
import socket
from server import start_server_thread
from pet_ui import DesktopPet
from config import HTTP_HOST, HTTP_PORT


def check_already_running():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        s.bind((HTTP_HOST, HTTP_PORT))
        s.close()
        return False
    except OSError:
        return True


def main():
    if check_already_running():
        print("Desktop pet is already running (port 19999 in use).")
        sys.exit(0)

    print("Starting desktop pet...")
    start_server_thread()
    print(f"Server started on {HTTP_HOST}:{HTTP_PORT}")

    pet = DesktopPet()
    pet.run()


if __name__ == "__main__":
    main()
