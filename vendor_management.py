
import json


def add_vendor(vendors, vendor_name, food_type, pitch_location):
    if not vendor_name or not vendor_name.strip():
        raise ValueError("Vendor name is required.")

    if not food_type or not food_type.strip():
        raise ValueError("Food type is required.")

    if not pitch_location or not pitch_location.strip():
        raise ValueError("Pitch location is required.")

    next_vendor_id = max(
        (vendor["vendor_id"] for vendor in vendors),
        default=0
    ) + 1

    new_vendor = {
        "vendor_id": next_vendor_id,
        "vendor_name": vendor_name.strip(),
        "food_type": food_type.strip(),
        "pitch_location": pitch_location.strip()
    }

    vendors.append(new_vendor)

    return new_vendor


def view_vendors(vendors):
    return list(vendors)


def display_vendors(vendors):
    if not vendors:
        print("There are no vendors currently registered.")
        return

    for vendor in vendors:
        print(f"Vendor ID: {vendor['vendor_id']}")
        print(f"Vendor Name: {vendor['vendor_name']}")
        print(f"Food Type: {vendor['food_type']}")
        print(f"Pitch Location: {vendor['pitch_location']}")
        print()


def update_vendor(vendors, vendor_id, food_type):
    for vendor in vendors:
        if vendor["vendor_id"] == vendor_id:
            if not food_type or not food_type.strip():
                raise ValueError("Food type is required.")

            vendor["food_type"] = food_type.strip()
            return vendor

    raise ValueError("Vendor not found.")


def delete_vendor(vendors, vendor_id):
    for vendor in vendors:
        if vendor["vendor_id"] == vendor_id:
            deleted_vendor = vendor.copy()
            vendors.remove(vendor)
            return deleted_vendor

    raise ValueError("Vendor not found.")


def save_vendors(vendors, filename):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(vendors, file, indent=4)


def load_vendors(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def get_vendor(vendors, vendor_id):
    for vendor in vendors:
        if vendor["vendor_id"] == vendor_id:
            return vendor.copy()

    return None


def get_all_vendors(vendors):
    return [vendor.copy() for vendor in vendors]


def run_menu():
    while True:
        print("\nMusic Festival Vendor Management")
        print("1. Add vendor")
        print("2. View vendors")
        print("3. Update vendor")
        print("4. Delete vendor")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "0":
            print("Exiting Vendor Management.")
            break

        if choice not in ["1", "2", "3", "4"]:
            print("Invalid choice. Please select a valid option.")
            continue

        print("This option is not available yet.")