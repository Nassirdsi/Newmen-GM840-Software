
import hid

print("\n========== NXK DEVICE SCANNER ==========\n")

for device in hid.enumerate():
    print("----------------------------------------")
    print("Name:         ", device.get("product_string"))
    print("Hersteller:   ", device.get("manufacturer_string"))
    print("Vendor ID:    ", hex(device.get("vendor_id", 0)))
    print("Product ID:   ", hex(device.get("product_id", 0)))
    print("Usage Page:   ", hex(device.get("usage_page", 0)))
    print("Usage:        ", hex(device.get("usage", 0)))
    print("Interface:    ", device.get("interface_number"))
    print("Serial:       ", device.get("serial_number"))

print("\n========== SCAN COMPLETE ==========")
