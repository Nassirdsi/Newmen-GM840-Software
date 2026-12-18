
import hid

VID = 0x258A
PID = 0x0049
REPORT_ID = 5
REPORT_SIZE = 6

devices = hid.enumerate(VID, PID)

target = None

for info in devices:
    path = info.get("path", b"")

    if b"Col05" in path:
        target = info
        break

if target is None:
    print("Col05 wurde nicht gefunden.")
    raise SystemExit

device = hid.device()

try:
    device.open_path(target["path"])

    print("GM840 verbunden.")
    print("\nLese RGB-Status vor der Änderung...")

    before = device.get_feature_report(
        REPORT_ID,
        REPORT_SIZE
    )

    print("Vorher:", list(before))

    input("\nJetzt Fn + X drücken und danach hier Enter drücken...")

    after = device.get_feature_report(
        REPORT_ID,
        REPORT_SIZE
    )

    print("Nachher:", list(after))

    if before == after:
        print("\nKeine Veränderung festgestellt.")
    else:
        print("\nÄNDERUNG FESTGESTELLT!")

finally:
    device.close()
