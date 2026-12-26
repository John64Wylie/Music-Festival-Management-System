import json
from pathlib import Path

DEFAULT_VENDOR_FILE = Path(__file__).with_name("vendors.json")

def _normalise_text(value, field_name):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field_name} is required.")
    return value.strip()

def _find_vendor(vendors, vendor_id):
    if isinstance(vendor_id, bool):
        return None

    try:
        requested_id = int(vendor_id)
    except (TypeError, ValueError):
        return None

    for vendor in vendors:
        if vendor.get("vendor_id") == requested_id:
            return vendor

    return None

def add_vendor(vendors, vendor_name, food_type, pitch_location):
    if not isinstance(vendors, list):
        raise TypeError("Vendor records must be stored in a list.")

    clean_name = _normalise_text(vendor_name, "Vendor name")
    clean_food_type = _normalise_text(food_type, "Food type")
    clean_pitch_location = _normalise_text(
        pitch_location, "Pitch location"
    )

    existing_ids = [
        vendor.get("vendor_id", 0)
        for vendor in vendors
        if isinstance(vendor.get("vendor_id", 0), int)
        and not isinstance(vendor.get("vendor_id", 0), bool)
    ]

    next_vendor_id = max(existing_ids, default=0) + 1

    new_vendor = {
        "vendor_id": next_vendor_id,
        "vendor_name": clean_name,
        "food_type": clean_food_type,
        "pitch_location": clean_pitch_location
    }

    vendors.append(new_vendor)

    return new_vendor.copy()

def view_vendors(vendors):
    return [vendor.copy() for vendor in vendors]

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

def update_vendor(
    vendors,
    vendor_id,
    vendor_name=None,
    food_type=None,
    pitch_location=None
):
    vendor = _find_vendor(vendors, vendor_id)

    if vendor is None:
        raise ValueError("Vendor not found.")

    updates = {}

    if vendor_name is not None:
        updates["vendor_name"] = _normalise_text(
            vendor_name, "Vendor name"
        )

    if food_type is not None:
        updates["food_type"] = _normalise_text(
            food_type, "Food type"
        )

    if pitch_location is not None:
        updates["pitch_location"] = _normalise_text(
            pitch_location, "Pitch location"
        )

    if not updates:
        raise ValueError("At least one vendor detail must be provided.")

    vendor.update(updates)

    return vendor.copy()

def delete_vendor(vendors, vendor_id):
    vendor = _find_vendor(vendors, vendor_id)

    if vendor is None:
        raise ValueError("Vendor not found.")

    deleted_vendor = vendor.copy()
    vendors.remove(vendor)

    return deleted_vendor

def save_vendors(vendors, filename=DEFAULT_VENDOR_FILE):
    if not isinstance(vendors, list):
        raise TypeError("Vendor records must be stored in a list.")

    file_path = Path(filename)
    file_path.parent.mkdir(parents=True, exist_ok=True)

    with file_path.open("w", encoding="utf-8") as file:
        json.dump(vendors, file, indent=4, ensure_ascii=False)

def load_vendors(filename=DEFAULT_VENDOR_FILE):
    file_path = Path(filename)

    try:
        with file_path.open("r", encoding="utf-8") as file:
            vendors = json.load(file)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError as error:
        raise ValueError(
            "Vendor data file contains invalid JSON."
        ) from error

    if not isinstance(vendors, list):
        raise ValueError(
            "Vendor data file must contain a list of vendor records."
        )

    required_fields = {
        "vendor_id",
        "vendor_name",
        "food_type",
        "pitch_location"
    }

    for vendor in vendors:
        if not isinstance(vendor, dict):
            raise ValueError(
                "Vendor data file contains an invalid vendor record."
            )

        if not required_fields.issubset(vendor):
            raise ValueError(
                "Vendor data file contains an invalid vendor record."
            )

        if (
            not isinstance(vendor["vendor_id"], int)
            or isinstance(vendor["vendor_id"], bool)
        ):
            raise ValueError("Vendor IDs must be integers.")

        for field in (
            "vendor_name",
            "food_type",
            "pitch_location"
        ):
            if not isinstance(vendor[field], str) or not vendor[field].strip():
                raise ValueError(
                    f"{field.replace('_', ' ').capitalize()} is required."
                )

    return vendors

def get_vendor(vendors, vendor_id):
    vendor = _find_vendor(vendors, vendor_id)

    if vendor is not None:
        return vendor.copy()

    return None

def get_all_vendors(vendors):
    return [vendor.copy() for vendor in vendors]

def _read_vendor_id():
    value = input("Enter vendor ID: ").strip()

    try:
        vendor_id = int(value)
    except ValueError as error:
        raise ValueError(
            "Vendor ID must be a whole number."
        ) from error

    if vendor_id < 1:
        raise ValueError("Vendor ID must be a positive number.")

    return vendor_id

def vendor_menu(vendors=None, filename=DEFAULT_VENDOR_FILE):
    if vendors is None:
        try:
            vendors = load_vendors(filename)
        except (OSError, ValueError) as error:
            print(f"Unable to load vendor data: {error}")
            vendors = []

    changed = False

    while True:
        print("\nMusic Festival Vendor Management")
        print("1. Add vendor")
        print("2. View vendors")
        print("3. Update vendor")
        print("4. Delete vendor")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice in ("0", "5"):
            if changed or not Path(filename).exists():
                try:
                    save_vendors(vendors, filename)
                    print("Vendor information saved successfully.")
                except OSError as error:
                    print(f"Unable to save vendor information: {error}")

            print("Exiting Vendor Management.")
            break

        elif choice == "1":
            try:
                vendor_name = input("Enter vendor name: ")
                food_type = input("Enter food type: ")
                pitch_location = input("Enter pitch location: ")

                vendor = add_vendor(
                    vendors,
                    vendor_name,
                    food_type,
                    pitch_location
                )

                changed = True

                print(
                    f"Vendor added successfully. "
                    f"Vendor ID: {vendor['vendor_id']}"
                )

            except ValueError as error:
                print(error)

        elif choice == "2":
            display_vendors(view_vendors(vendors))

        elif choice == "3":
            try:
                vendor_id = _read_vendor_id()

                if get_vendor(vendors, vendor_id) is None:
                    raise ValueError("Vendor not found.")

                print("1. Update vendor name")
                print("2. Update food type")
                print("3. Update pitch location")

                detail_choice = input(
                    "Choose the detail to update: "
                ).strip()

                if detail_choice == "1":
                    updated = update_vendor(
                        vendors,
                        vendor_id,
                        vendor_name=input("Enter new vendor name: ")
                    )

                elif detail_choice == "2":
                    updated = update_vendor(
                        vendors,
                        vendor_id,
                        food_type=input("Enter new food type: ")
                    )

                elif detail_choice == "3":
                    updated = update_vendor(
                        vendors,
                        vendor_id,
                        pitch_location=input("Enter new pitch location: ")
                    )

                else:
                    print("Invalid update choice.")
                    continue

                changed = True

                print(
                    f"Vendor {updated['vendor_id']} "
                    "updated successfully."
                )

            except ValueError as error:
                print(error)

        elif choice == "4":
            try:
                vendor_id = _read_vendor_id()

                deleted = delete_vendor(vendors, vendor_id)
                changed = True

                print(
                    f"Vendor {deleted['vendor_id']} "
                    "deleted successfully."
                )

            except ValueError as error:
                print(error)

        else:
            print("Invalid choice. Please select a valid option.")

def run_menu(vendors=None, filename=DEFAULT_VENDOR_FILE):
    return vendor_menu(vendors, filename)

if __name__ == "__main__":
    vendor_menu()