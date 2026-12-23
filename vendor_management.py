
def add_vendor(vendors, vendor_name, food_type, pitch_location):

    next_vendor_id = max(
        (vendor["vendor_id"] for vendor in vendors),
        default=0
    ) + 1

    new_vendor = {
        "vendor_id": next_vendor_id,
        "vendor_name": vendor_name,
        "food_type": food_type,
        "pitch_location": pitch_location
    }

    vendors.append(new_vendor)

    return new_vendor
