import pytest
import vendor_management as vm
import json


def test_add_vendor_with_valid_details():
    vendors = []

    new_vendor = vm.add_vendor(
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
        vm.add_vendor(
            vendors,
            vendor_name="",
            food_type="Street Food",
            pitch_location="North Field"
        )

    assert vendors == []

    with pytest.raises(ValueError, match="Food type is required"):
        vm.add_vendor(
            vendors,
            vendor_name="Festival Bites",
            food_type="",
            pitch_location="North Field"
        )

    assert vendors == []


def test_view_existing_vendors():
    vendors = [
        {
            "vendor_id": 1,
            "vendor_name": "Festival Bites",
            "food_type": "Street Food",
            "pitch_location": "North Field"
        },
        {
            "vendor_id": 2,
            "vendor_name": "Sweet Treats",
            "food_type": "Desserts",
            "pitch_location": "Main Arena"
        }
    ]

    result = vm.view_vendors(vendors)

    assert result == vendors
    assert len(result) == 2


def test_update_existing_vendor_food_type():
    vendors = [
        {
            "vendor_id": 1,
            "vendor_name": "Festival Bites",
            "food_type": "Street Food",
            "pitch_location": "North Field"
        }
    ]

    updated_vendor = vm.update_vendor(
        vendors,
        vendor_id=1,
        food_type="Burgers and Grills"
    )

    expected_vendor = {
        "vendor_id": 1,
        "vendor_name": "Festival Bites",
        "food_type": "Burgers and Grills",
        "pitch_location": "North Field"
    }

    assert updated_vendor == expected_vendor
    assert vendors == [expected_vendor]


def test_update_nonexistent_vendor():
    vendors = [
        {
            "vendor_id": 1,
            "vendor_name": "Festival Bites",
            "food_type": "Street Food",
            "pitch_location": "North Field"
        }
    ]

    original_vendors = [vendor.copy() for vendor in vendors]

    with pytest.raises(ValueError, match="Vendor not found"):
        vm.update_vendor(
            vendors,
            vendor_id=999,
            food_type="Burgers and Grills"
        )

    assert vendors == original_vendors


def test_delete_existing_vendor():
    vendors = [
        {
            "vendor_id": 1,
            "vendor_name": "Festival Bites",
            "food_type": "Street Food",
            "pitch_location": "North Field"
        }
    ]

    deleted_vendor = vm.delete_vendor(vendors, vendor_id=1)

    expected_vendor = {
        "vendor_id": 1,
        "vendor_name": "Festival Bites",
        "food_type": "Street Food",
        "pitch_location": "North Field"
    }

    assert deleted_vendor == expected_vendor
    assert vendors == []


def test_delete_nonexistent_vendor():
    vendors = [
        {
            "vendor_id": 1,
            "vendor_name": "Festival Bites",
            "food_type": "Street Food",
            "pitch_location": "North Field"
        }
    ]

    original_vendors = [vendor.copy() for vendor in vendors]

    with pytest.raises(ValueError, match="Vendor not found"):
        vm.delete_vendor(vendors, vendor_id=999)

    assert vendors == original_vendors


def test_menu_rejects_invalid_choice(monkeypatch, capsys):
    user_inputs = iter(["9", "0"])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: next(user_inputs)
    )

    vm.run_menu()

    captured = capsys.readouterr()

    assert "Invalid choice" in captured.out
    assert "Exiting Vendor Management" in captured.out


def test_view_vendors_when_none_registered(capsys):
    vendors = []

    vm.display_vendors(vendors)

    captured = capsys.readouterr()

    assert "There are no vendors currently registered." in captured.out


def test_add_vendor_rejects_whitespace_pitch_location():
    vendors = []

    with pytest.raises(ValueError, match="Pitch location is required"):
        vm.add_vendor(
            vendors,
            vendor_name="Festival Bites",
            food_type="Street Food",
            pitch_location="     "
        )

    assert vendors == []


def test_save_empty_vendor_list(tmp_path):
    vendors = []
    file_path = tmp_path / "vendors.json"

    vm.save_vendors(vendors, file_path)

    assert file_path.exists()

    with open(file_path, "r", encoding="utf-8") as file:
        saved_vendors = json.load(file)

    assert saved_vendors == []