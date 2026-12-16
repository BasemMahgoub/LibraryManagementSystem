
import pytest
import members as member_module


@pytest.fixture(autouse=True)
def reset_members():
    member_module.members.clear()
    member_module.next_member_id = 1


# Normal Tests

def test_register_member():
    result = member_module.register_member(
        "Ahmed", "ahmed@gmail.com"
    )

    assert result is True
    assert len(member_module.members) == 1


def test_get_all_members():
    member_module.register_member("Ahmed", "ahmed@gmail.com")

    result = member_module.get_all_members()

    assert len(result) == 1


def test_search_member():
    member_module.register_member("Ahmed Mohamed", "ahmed@gmail.com")

    result = member_module.search_member("Ahmed")

    assert len(result) == 1


# Edge Case Tests

def test_register_member_with_empty_name():
    result = member_module.register_member("", "ahmed@gmail.com")

    assert result is False


def test_register_duplicate_email():
    member_module.register_member("Ahmed", "ahmed@gmail.com")

    result = member_module.register_member(
        "Mohamed", "ahmed@gmail.com"
    )

    assert result is False


def test_search_non_existing_member():
    result = member_module.search_member("Ali")

    assert result == []


# Additional Tests

def test_update_member():
    member_module.register_member("Ahmed", "ahmed@gmail.com")

    result = member_module.update_member(
        1, "Mohamed", "mohamed@gmail.com"
    )

    assert result is True
    assert member_module.members[0]["name"] == "Mohamed"


def test_delete_member():
    member_module.register_member("Ahmed", "ahmed@gmail.com")

    result = member_module.delete_member(1)

    assert result is True
    assert len(member_module.members) == 0


def test_delete_non_existing_member():
    result = member_module.delete_member(100)

    assert result is False

#Bug reproduction
def test_register_duplicate_email_case_insensitive():
    member_module.register_member(
        "Ahmed", "Ahmed@gmail.com"
    )

    result = member_module.register_member(
        "Mohamed", "ahmed@gmail.com"
    )

    assert result is False

#Regression Testing
def test_register_different_emails():
    result1 = member_module.register_member(
        "Ahmed", "ahmed@gmail.com"
    )

    result2 = member_module.register_member(
        "Mohamed", "mohamed@gmail.com"
    )

    assert result1 is True
    assert result2 is True
    assert len(member_module.members) == 2
