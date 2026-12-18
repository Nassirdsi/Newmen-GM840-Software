
import hid

VID = 0x258A
PID = 0x0049

for device in hid.enumerate(VID, PID):
    if device.get("usage_page") != 0xFF00:
        continue

    path = device["path"]
    report_id = None
    size = None

    descriptor = None
    dev = hid.device()

    try:
        dev.open_path(path)
        descriptor = dev.get_report_descriptor()
        dev.close()
    except Exception as error:
        print("Descriptor-Fehler:", error)
        continue

    if 177 in descriptor:
        report_id = descriptor[descriptor.index(133) + 1]

        if 149 in descriptor:
            size = descriptor[descriptor.index(149) + 1]
        elif 150 in descriptor:
            pos = descriptor.index(150)
            size = descriptor[pos + 1] + (descriptor[pos + 2] << 8)

    if report_id is None or size is None:
        continue

    print(f"\nReport-ID: {report_id}, Größe: {size}")

    dev = hid.device()

    try:
        dev.open_path(path)
        result = dev.get_feature_report(report_id, size + 1)
        print("Antwort:", result[:32])
        print("Antwortlänge:", len(result))
        dev.close()

    except Exception as error:
        print("Lesefehler:", error)
