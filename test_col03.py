
import hid
import time

VID = 0x258A
PID = 0x0049

devices = hid.enumerate(VID, PID)

device_info = next(
    (
        d for d in devices
        if d.get("usage_page") == 0xFF00
        and b"Col03" in d.get("path", b"")
    ),
    None
)

if device_info is None:
    print("Col03 nicht gefunden.")
    raise SystemExit

keyboard = hid.device()

try:
    keyboard.open_path(device_info["path"])
    print("GM840 Col03 verbunden.")
    print("Lese 15 Sekunden lang...\n")

    keyboard.set_nonblocking(True)

    start = time.time()

    while time.time() - start < 15:
        data = keyboard.read(64)

        if data:
            print("Input-Report:", data)

        time.sleep(0.01)

finally:
    keyboard.close()
