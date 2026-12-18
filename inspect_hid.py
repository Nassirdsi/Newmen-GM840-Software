
import hid

VID = 0x258A
PID = 0x0049

devices = hid.enumerate(VID, PID)

for index, device in enumerate(devices):
    if device.get("usage_page") != 0xFF00:
        continue

    print(f"\n--- Gerät {index + 1} ---")
    print("Produkt:", device.get("product_string"))
    print("Interface:", device.get("interface_number"))
    print("Usage Page:", hex(device.get("usage_page")))
    print("Usage:", hex(device.get("usage")))
    print("Pfad:", device.get("path"))

    keyboard = hid.device()

    try:
        keyboard.open_path(device["path"])
        print("Öffnen: Erfolgreich")
        print("Hersteller:", keyboard.get_manufacturer_string())
        print("Produkt:", keyboard.get_product_string())
        keyboard.close()

    except Exception as error:
        print("Öffnen fehlgeschlagen:", error)
