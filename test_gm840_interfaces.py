
import hid

VID = 0x258A
PID = 0x0049

REPORTS = {
    "Col03": (3, 4),
    "Col05": (5, 6),
    "Col06": (6, 1032),
    "Col08": (8, 382),
}

devices = hid.enumerate(VID, PID)

for device in devices:
    path = device.get("path")
    product = device.get("product_string", "")
    
    if device.get("usage_page") != 0xFF00:
        continue

    collection = next(
        (name for name in REPORTS if name in str(path)),
        None
    )

    if collection is None:
        continue

    report_id, report_size = REPORTS[collection]

    print(f"\n--- {collection} ---")
    
    keyboard = hid.device()

    try:
        keyboard.open_path(path)
        print("Verbindung: Erfolgreich")

        try:
            response = keyboard.get_feature_report(
                report_id,
                report_size
            )
            print("Feature-Report:", response)
        except Exception as error:
            print("Lesefehler:", error)

    except Exception as error:
        print("Öffnungsfehler:", error)

    finally:
        keyboard.close()
