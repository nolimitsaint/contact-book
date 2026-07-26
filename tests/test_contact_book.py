"""
Baseline tests for contact_book.py.

These test the existing happy-path behavior and must keep passing after
the AI's changes. Add your own acceptance-criteria tests in a separate
file (e.g. test_acceptance.py) that the AI is NOT allowed to modify.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import contact_book as cb


def setup_function(_):
    # Use an isolated data file per test run
    cb.DATA_FILE = "test_contacts.json"
    if os.path.exists(cb.DATA_FILE):
        os.remove(cb.DATA_FILE)


def teardown_function(_):
    if os.path.exists(cb.DATA_FILE):
        os.remove(cb.DATA_FILE)


def test_add_contact():
    contacts = []
    cb.add_contact(contacts, "Alice", "555-1234", "alice@example.com")
    assert len(contacts) == 1
    assert contacts[0]["name"] == "Alice"


def test_remove_contact():
    contacts = []
    cb.add_contact(contacts, "Bob", "555-5678", "bob@example.com")
    removed = cb.remove_contact(contacts, "bob")
    assert removed["name"] == "Bob"
    assert len(contacts) == 0


def test_search_contact():
    contacts = []
    cb.add_contact(contacts, "Charlie", "555-0000", "charlie@example.com")
    results = cb.search_contact(contacts, "char")
    assert len(results) == 1


def test_update_contact():
    contacts = []
    cb.add_contact(contacts, "Dana", "555-1111", "dana@example.com")
    cb.update_contact(contacts, "Dana", phone="555-9999")
    assert contacts[0]["phone"] == "555-9999"


def test_list_contacts_sorted():
    contacts = []
    cb.add_contact(contacts, "Zed", "555-2222", "zed@example.com")
    cb.add_contact(contacts, "Amy", "555-3333", "amy@example.com")
    result = cb.list_contacts(contacts)
    assert result[0]["name"] == "Amy"
