import pytest
from unittest.mock import patch, Mock
import requests

from employee_repository import EmployeeRepository

SAMPLE_UNSORTED = [
    {"id": 3, "name": "Alice"},
    {"id": 1, "name": "Bob"},
    {"id": 2, "name": "Charlie"}
]

EXPECTED_SORTED = [
    {"id": 1, "name": "Bob"},
    {"id": 2, "name": "Charlie"},
    {"id": 3, "name": "Alice"}
]

@patch('requests.get')
def test_successful_retrieval_and_sorting(mock_get):
    mock_resp = Mock()
    mock_resp.status_code = 200
    mock_resp.json.return_value = SAMPLE_UNSORTED
    mock_resp.raise_for_status = Mock()
    mock_get.return_value = mock_resp

    repo = EmployeeRepository("http://fake.api/employees")
    result = repo.get_employees()

    assert result == EXPECTED_SORTED
    mock_get.assert_called_once_with("http://fake.api/employees")

@patch('requests.get')
def test_sorting_by_id_unsorted(mock_get):
    unordered = [
        {"id": 2},
        {"id": 3},
        {"id": 1}
    ]
    mock_resp = Mock()
    mock_resp.status_code = 200
    mock_resp.json.return_value = unordered
    mock_resp.raise_for_status = Mock()
    mock_get.return_value = mock_resp

    repo = EmployeeRepository("http://fake.api/employees")
    result = repo.get_employees()
    assert [e['id'] for e in result] == [1, 2, 3]

@patch('requests.get')
def test_error_handling_non_200_raises(mock_get):
    mock_resp = Mock()
    mock_resp.status_code = 500
    mock_resp.json.return_value = {"error": "server error"}
    mock_resp.raise_for_status.side_effect = requests.HTTPError("500 Server Error")
    mock_get.return_value = mock_resp

    repo = EmployeeRepository("http://fake.api/employees")
    with pytest.raises(requests.HTTPError):
        repo.get_employees()

@patch('requests.get')
def test_json_not_a_list_raises_valueerror(mock_get):
    mock_resp = Mock()
    mock_resp.status_code = 200
    mock_resp.json.return_value = {"id": 1, "name": "NotAList"}
    mock_resp.raise_for_status = Mock()
    mock_get.return_value = mock_resp

    repo = EmployeeRepository("http://fake.api/employees")
    with pytest.raises(ValueError):
        repo.get_employees()
