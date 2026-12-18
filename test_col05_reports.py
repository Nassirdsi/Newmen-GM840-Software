
import hid

VID = 0x258A
PID = 0x0049

devices = hid.enumerate(VID, PID)

info = next(
    (
        d for d in devices
        if d.get("usage_page") == 0xFF00
        and b"Col05" in d.get("path", b"")
    ),
    None
)

if info is None:
    print("Col05 nicht gefunden.")
    raise SystemExit

device = hid.device()

try:
    device.open_path(info["path"])

    for report_id in range(1, 16):
        try:
            result = device.get_feature_report(report_id, 6)
            print(f"Report {report_id}: {result}")
        except Exception as error:
            print(f"Report {report_id}: Lesefehler")

finally:
    device.close()
