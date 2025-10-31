import requests

class EmployeeRepository:

    def __init__(self, url: str):
        self.url = url

    def get_employees(self):
        resp = requests.get(self.url)
        resp.raise_for_status()

        employees = resp.json()
        if not isinstance(employees, list):
            raise ValueError("Expected a list of employees")

        sorted_employees = sorted(employees, key=lambda e: e.get('id', 0))
        return sorted_employees