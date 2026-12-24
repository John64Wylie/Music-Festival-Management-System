import pytest
import vendor_management as vm
import json


def test_add_vendor_with_valid_details():
    vendors = []

    new_vendor = vm.add_vendor(
        vendors, "Festival Bites", "Street Food", "North Field"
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
        vm.add_vendor(vendors, "", "Street Food", "North Field")

    assert vendors == []

    with pytest.raises(ValueError, match="Food type is required"):
        vm.add_vendor(vendors, "Festival Bites", "", "North Field")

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
        vendors, vendor_id=1, food_type="Burgers and Grills"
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
        vm.update_vendor(vendors, vendor_id=999, food_type="Burgers")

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

    assert deleted_vendor == {
        "vendor_id": 1,
        "vendor_name": "Festival Bites",
        "food_type": "Street Food",
        "pitch_location": "North Field"
    }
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
        vm.add_vendor(vendors, "Festival Bites", "Street Food", "     ")

    assert vendors == []


def test_save_empty_vendor_list(tmp_path):
    vendors = []
    file_path = tmp_path / "vendors.json"

    vm.save_vendors(vendors, file_path)

    assert file_path.exists()

    with open(file_path, "r", encoding="utf-8") as file:
        saved_vendors = json.load(file)

    assert saved_vendors == []


def test_load_vendors_when_json_file_does_not_exist(tmp_path):
    file_path = tmp_path / "missing_vendors.json"

    assert not file_path.exists()

    vendors = vm.load_vendors(file_path)

    assert vendors == []
    assert not file_path.exists()


def test_add_several_vendors_with_unique_ids():
    vendors = []

    first_vendor = vm.add_vendor(
        vendors, "Festival Bites", "Street Food", "North Field"
    )

    second_vendor = vm.add_vendor(
        vendors, "Sweet Treats", "Desserts", "Main Arena"
    )

    third_vendor = vm.add_vendor(
        vendors, "Pizza Paradise", "Italian Food", "South Field"
    )

    assert [
        first_vendor["vendor_id"],
        second_vendor["vendor_id"],
        third_vendor["vendor_id"]
    ] == [1, 2, 3]

    assert len(vendors) == 3
    assert len({vendor["vendor_id"] for vendor in vendors}) == 3

    assert [vendor["vendor_name"] for vendor in vendors] == [
        "Festival Bites",
        "Sweet Treats",
        "Pizza Paradise"
    ]

    assert [vendor["food_type"] for vendor in vendors] == [
        "Street Food",
        "Desserts",
        "Italian Food"
    ]

    assert [vendor["pitch_location"] for vendor in vendors] == [
        "North Field",
        "Main Arena",
        "South Field"
    ]


def test_save_and_load_vendor_information(tmp_path):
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
        },
        {
            "vendor_id": 3,
            "vendor_name": "Pizza Paradise",
            "food_type": "Italian Food",
            "pitch_location": "South Field"
        }
    ]

    file_path = tmp_path / "festival_vendors.json"

    vm.save_vendors(vendors, file_path)

    assert file_path.exists()

    loaded_vendors = vm.load_vendors(file_path)

    assert loaded_vendors == vendors
    assert len(loaded_vendors) == 3

    for original, loaded in zip(vendors, loaded_vendors):
        assert loaded["vendor_id"] == original["vendor_id"]
        assert loaded["vendor_name"] == original["vendor_name"]
        assert loaded["food_type"] == original["food_type"]
        assert loaded["pitch_location"] == original["pitch_location"]


def test_retrieve_individual_and_all_vendors():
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

    individual_vendor = vm.get_vendor(vendors, vendor_id=1)
    all_vendors = vm.get_all_vendors(vendors)

    expected_vendor = {
        "vendor_id": 1,
        "vendor_name": "Festival Bites",
        "food_type": "Street Food",
        "pitch_location": "North Field"
    }

    assert individual_vendor == expected_vendor
    assert all_vendors == vendors
    assert len(all_vendors) == 2

    assert all_vendors[0] == {
        "vendor_id": 1,
        "vendor_name": "Festival Bites",
        "food_type": "Street Food",
        "pitch_location": "North Field"
    }

    assert all_vendors[1] == {
        "vendor_id": 2,
        "vendor_name": "Sweet Treats",
        "food_type": "Desserts",
        "pitch_location": "Main Arena"
    }