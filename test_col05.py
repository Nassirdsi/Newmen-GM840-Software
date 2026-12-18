
import hid
import time

VID = 0x258A
PID = 0x0049

devices = hid.enumerate(VID, PID)

device_info = next(
    (
        d for d in devices
        if d.get("usage_page") == 0xFF00
        and b"Col05" in d.get("path", b"")
    ),
    None
)

if device_info is None:
    print("Col05 nicht gefunden.")
    raise SystemExit

keyboard = hid.device()

try:
    keyboard.open_path(device_info["path"])
    print("GM840 Col05 verbunden.\n")

    for i in range(10):
        try:
            response = keyboard.get_feature_report(5, 6)
            print(f"Abfrage {i + 1}: {response}")
        except Exception as error:
            print(f"Fehler: {error}")

        time.sleep(0.5)

finally:
    keyboard.close()
