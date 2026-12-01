from typing import Dict, List, Optional

from constants import GRADE_THRESHOLDS, MAX_MARK, MIN_MARK

_students: Dict[int, dict] = {}
_next_id = 1


def calculate_grade(mark: float) -> str:
    """Return the letter grade for a mark between 0 and 100."""
    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        raise ValueError("Mark must be a number")
    if mark < MIN_MARK or mark > MAX_MARK:
        raise ValueError("Mark must be between 0 and 100")
    for limit, grade in GRADE_THRESHOLDS:
        if mark >= limit:
            return grade


def validate_student(data: dict) -> Optional[str]:
    """Return an error message if the data is invalid, else None."""
    if not isinstance(data, dict):
        return "Invalid JSON body"
    name = data.get("name")
    mark = data.get("mark")
    if not isinstance(name, str) or not name.strip():
        return "Name is required"
    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        return "Mark must be a number"
    if mark < MIN_MARK or mark > MAX_MARK:
        return "Mark must be between 0 and 100"
    return None


def list_students() -> List[dict]:
    """Return all student records."""
    return list(_students.values())


def create_student(data: dict) -> dict:
    """Create a student with a unique ID and store it."""
    global _next_id
    student = {"id": _next_id, "name": data["name"].strip(), "mark": data["mark"]}
    _students[_next_id] = student
    _next_id += 1
    return student


def update_student(student_id: int, data: dict) -> Optional[dict]:
    """Update a student. Return None if the ID does not exist."""
    student = _students.get(student_id)
    if student is None:
        return None
    student["name"] = data["name"].strip()
    student["mark"] = data["mark"]
    return student


def delete_student(student_id: int) -> bool:
    """Delete a student. Return False if the ID does not exist."""
    return _students.pop(student_id, None) is not None
