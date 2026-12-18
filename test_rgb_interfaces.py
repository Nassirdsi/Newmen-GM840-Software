import hid

VID = 0x258A
PID = 0x0049

print("=== NEWMEN GM840 – HID-SCHNITTSTELLEN ===")

devices = hid.enumerate(VID, PID)

for i, device in enumerate(devices, 1):
    print(f"\nSchnittstelle {i}")
    print("Interface:", device.get("interface_number"))
    print("Usage Page:", hex(device.get("usage_page") or 0))
    print("Usage:", hex(device.get("usage") or 0))
    print("Produkt:", device.get("product_string"))
    print("Hersteller:", device.get("manufacturer_string"))
    print("Input Report:", device.get("input_report_length"))
    print("Output Report:", device.get("output_report_length"))
    print("Feature Report:", device.get("feature_report_length"))

print("\nDiagnose abgeschlossen. Es wurden keine Befehle gesendet.")
