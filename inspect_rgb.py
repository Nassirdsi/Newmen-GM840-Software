
import hid

VID = 0x258A
PID = 0x0049

for device_info in hid.enumerate(VID, PID):
    if device_info.get("usage_page") != 0xFF00:
        continue

    print("\n================================")
    print("Interface:", device_info.get("interface_number"))
    print("Path:", device_info.get("path"))

    device = hid.device()

    try:
        device.open_path(device_info["path"])
        print("Verbindung: OK")
        print("Hersteller:", device.get_manufacturer_string())
        print("Produkt:", device.get_product_string())
    except Exception as error:
        print("Fehler:", error)
    finally:
        device.close()

print("\nUntersuchung abgeschlossen.")
