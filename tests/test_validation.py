"""
Unit tests for the input validation and error handling added to
contact_book.py.
"""

import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import contact_book as cb


def setup_function(_):
    cb.DATA_FILE = "test_contacts.json"
    if os.path.exists(cb.DATA_FILE):
        os.remove(cb.DATA_FILE)


def teardown_function(_):
    if os.path.exists(cb.DATA_FILE):
        os.remove(cb.DATA_FILE)


# --- add_contact: name validation ---

def test_add_contact_rejects_empty_name():
    contacts = []
    with pytest.raises(ValueError):
        cb.add_contact(contacts, "", "555-1234", "alice@example.com")
    assert contacts == []


def test_add_contact_rejects_whitespace_only_name():
    contacts = []
    with pytest.raises(ValueError):
        cb.add_contact(contacts, "   ", "555-1234", "alice@example.com")
    assert contacts == []


# --- add_contact: phone validation ---

def test_add_contact_rejects_phone_with_letters():
    contacts = []
    with pytest.raises(ValueError):
        cb.add_contact(contacts, "Alice", "555-CALL", "alice@example.com")
    assert contacts == []


def test_add_contact_rejects_phone_with_disallowed_symbols():
    contacts = []
    with pytest.raises(ValueError):
        cb.add_contact(contacts, "Alice", "+1-555-1234", "alice@example.com")
    assert contacts == []


def test_add_contact_rejects_phone_with_no_digits():
    contacts = []
    with pytest.raises(ValueError):
        cb.add_contact(contacts, "Alice", "(-- )", "alice@example.com")
    assert contacts == []


def test_add_contact_accepts_plausible_phone_formats():
    contacts = []
    cb.add_contact(contacts, "Alice", "555-1234", "alice@example.com")
    cb.add_contact(contacts, "Bob", "(555) 123-4567", "bob@example.com")
    cb.add_contact(contacts, "Carl", "555 123 4567", "carl@example.com")
    assert len(contacts) == 3


# --- add_contact: email validation ---

def test_add_contact_rejects_email_without_at_sign():
    contacts = []
    with pytest.raises(ValueError):
        cb.add_contact(contacts, "Alice", "555-1234", "not-an-email")
    assert contacts == []


def test_add_contact_rejects_email_without_dot_after_at():
    contacts = []
    with pytest.raises(ValueError):
        cb.add_contact(contacts, "Alice", "555-1234", "alice@example")
    assert contacts == []


# --- update_contact: validation ---

def test_update_contact_rejects_invalid_phone_and_leaves_contact_unchanged():
    contacts = []
    cb.add_contact(contacts, "Dana", "555-1111", "dana@example.com")
    with pytest.raises(ValueError):
        cb.update_contact(contacts, "Dana", phone="not-a-phone")
    assert contacts[0]["phone"] == "555-1111"


def test_update_contact_rejects_invalid_email_and_leaves_contact_unchanged():
    contacts = []
    cb.add_contact(contacts, "Dana", "555-1111", "dana@example.com")
    with pytest.raises(ValueError):
        cb.update_contact(contacts, "Dana", email="not-an-email")
    assert contacts[0]["email"] == "dana@example.com"


def test_update_contact_happy_path_still_works():
    contacts = []
    cb.add_contact(contacts, "Dana", "555-1111", "dana@example.com")
    updated = cb.update_contact(contacts, "Dana", phone="555-9999")
    assert updated["phone"] == "555-9999"


# --- load_contacts: missing / corrupted file handling ---

def test_load_contacts_returns_empty_list_when_file_missing():
    assert not os.path.exists(cb.DATA_FILE)
    assert cb.load_contacts() == []


def test_load_contacts_raises_clear_error_on_corrupted_json():
    with open(cb.DATA_FILE, "w") as f:
        f.write("{ this is not valid json ]")

    with pytest.raises(ValueError):
        cb.load_contacts()
