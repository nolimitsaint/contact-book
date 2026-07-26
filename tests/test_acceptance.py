"""
ACCEPTANCE TESTS — written by St Angelo, not to be modified by the AI.

These encode the acceptance criteria for the "add input validation and
error handling" task. Edit the specifics if you change the task scope,
but keep this file as the one the agent is instructed not to touch.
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


def test_rejects_empty_name():
    """Adding a contact with a blank name should be rejected, not silently stored."""
    contacts = []
    with pytest.raises(ValueError):
        cb.add_contact(contacts, "", "555-1234", "alice@example.com")
    assert len(contacts) == 0


def test_rejects_invalid_email_format():
    """Adding a contact with a malformed email should be rejected, not silently stored."""
    contacts = []
    with pytest.raises(ValueError):
        cb.add_contact(contacts, "Alice", "555-1234", "not-an-email")
    assert len(contacts) == 0
