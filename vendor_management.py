def add_vendor(vendors, vendor_name, food_type, pitch_location):
    if not vendor_name or not vendor_name.strip():
        raise ValueError("Vendor name is required.")

    if not food_type or not food_type.strip():
        raise ValueError("Food type is required.")

    next_vendor_id = max(
        (vendor["vendor_id"] for vendor in vendors),
        default=0
    ) + 1

    new_vendor = {
        "vendor_id": next_vendor_id,
        "vendor_name": vendor_name.strip(),
        "food_type": food_type.strip(),
        "pitch_location": pitch_location
    }

    vendors.append(new_vendor)

    return new_vendor


def view_vendors(vendors):
    return list(vendors)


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