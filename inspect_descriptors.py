
import hid

VID = 0x258A
PID = 0x0049

for device in hid.enumerate(VID, PID):
    if device.get("usage_page") != 0xFF00:
        continue

    print("\n------------------------------")
    print("Pfad:", device["path"])
    print("Interface:", device.get("interface_number"))
    print("Usage:", device.get("usage"))

    dev = hid.device()

    try:
        dev.open_path(device["path"])

        print("Verbindung erfolgreich")

        if hasattr(dev, "get_report_descriptor"):
            descriptor = dev.get_report_descriptor()
            print("Descriptor:", descriptor)
        else:
            print("Descriptor-Funktion nicht verfügbar")

        dev.close()

    except Exception as error:
        print("Fehler:", error)
