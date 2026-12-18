
import hid

VENDOR_ID = 0x258A
PRODUCT_ID = 0x0049

devices = hid.enumerate(VENDOR_ID, PRODUCT_ID)

print("NXK - Newmen GM840 USB Diagnostic")
print("=" * 45)

if not devices:
    print("Keine passenden USB-Schnittstellen gefunden.")
else:
    for index, device in enumerate(devices, start=1):
        print(f"\nSchnittstelle {index}")
        print("-" * 30)
        print("Name:", device.get("product_string"))
        print("Hersteller:", device.get("manufacturer_string"))
        print("VID:", hex(device.get("vendor_id", 0)))
        print("PID:", hex(device.get("product_id", 0)))
        print("Interface:", device.get("interface_number"))
        print("Usage Page:", hex(device.get("usage_page", 0)))
        print("Usage:", hex(device.get("usage", 0)))
        print("Input Report:", device.get("max_input_report_len"))
        print("Output Report:", device.get("max_output_report_len"))
        print("Feature Report:", device.get("max_feature_report_len"))

print("\nDiagnose abgeschlossen.")
