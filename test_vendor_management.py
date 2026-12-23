import pytest
from vendor_management import add_vendor


def test_add_vendor_with_valid_details():
    vendors = []

    new_vendor = add_vendor(
        vendors,
        vendor_name="Festival Bites",
        food_type="Street Food",
        pitch_location="North Field"
    )

    expected_vendor = {
        "vendor_id": 1,
        "vendor_name": "Festival Bites",
        "food_type": "Street Food",
        "pitch_location": "North Field"
    }

    assert new_vendor == expected_vendor
    assert vendors == [expected_vendor]


def test_add_vendor_rejects_missing_information():
    vendors = []

    with pytest.raises(ValueError, match="Vendor name is required"):
        add_vendor(
            vendors,
            vendor_name="",
            food_type="Street Food",
            pitch_location="North Field"
        )

    assert vendors == []

    with pytest.raises(ValueError, match="Food type is required"):
        add_vendor(
            vendors,
            vendor_name="Festival Bites",
            food_type="",
            pitch_location="North Field"
        )

    assert vendors == []
