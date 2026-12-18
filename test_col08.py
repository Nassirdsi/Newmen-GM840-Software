
import hid

VID = 0x258A
PID = 0x0049

for info in hid.enumerate(VID, PID):
    if b"Col08" not in info.get("path", b""):
        continue

    device = hid.device()

    try:
        device.open_path(info["path"])

        print("Col08 verbunden.")

        try:
            result = device.get_feature_report(8, 382)

            print("Report 8 erfolgreich gelesen.")
            print("Länge:", len(result))
            print("Daten:", list(result[:40]))

        except Exception as error:
            print("Lesefehler:", repr(error))

    finally:
        device.close()
