
import hid

VID = 0x258A
PID = 0x0049

for info in hid.enumerate(VID, PID):
    if b"Col06" not in info.get("path", b""):
        continue

    device = hid.device()

    try:
        device.open_path(info["path"])

        print("Col06 verbunden.")

        try:
            result = device.get_feature_report(6, 1032)
            print("Report 6 erfolgreich gelesen.")
            print("Länge:", len(result))
            print("Erste 40 Bytes:", list(result[:40]))

        except Exception as error:
            print("Lesefehler:", repr(error))

    finally:
        device.close()
