import pytest
from my_python_project.main import fetch_status

# Test Case 1: Valid URL returning status 200
def test_fetch_status_success():
    status = fetch_status("https://api.github.com")
    assert status == 200

# Test Case 2: Non-existent endpoint returning status 404
def test_fetch_status_not_found():
    status = fetch_status("https://api.github.com/nonexistent_endpoint_12345")
    assert status == 404

# Test Case 3: Verify the function returns an integer type
def test_fetch_status_return_type():
    status = fetch_status("https://api.github.com")
    assert isinstance(status, int)