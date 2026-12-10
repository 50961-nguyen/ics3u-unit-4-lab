"""
Grader for the Unit 4 Holiday Letter lab.
"""

import functools
import importlib.util
import json
import os
import re
from pathlib import Path
from types import ModuleType

import pytest

TIER_ORDER = ["bronze", "silver", "gold"]
TIER_MAX = {"bronze": 70, "silver": 85, "gold": 100}
TIER_FILE = re.compile(r"^unit\d+_lab_(bronze|silver|gold)\.py$")
LAB_DIR = Path(__file__).resolve().parent
INPUT_NAME = "holiday_letter.txt"
OUTPUT_NAME = "transformed_holiday_letter.txt"

LETTER_TEXT = """Dear Grandma and Grandpa,

The snow keeps falling on our street,
We hung the stockings by the fire,
Happy holidays from all of us!

Grandpa lit the fireplace tonight,
Cousins built a snowman,
We sipped cocoa by the tree
Snow fell all night long!
We baked gingerbread cookies all day,

Dad hung the sparkling lights
Mom sang carols in the kitchen,
Grandpa told us funny stories by the fire!

With warm wishes,
Love, Your Grandchild
"""

EXTRA_CASES = ["abcde", "abcdefg", "hi there"]


def _find_student_file() -> Path:
    matches = [p for p in LAB_DIR.glob("unit*_lab_*.py") if TIER_FILE.match(p.name)]
    if len(matches) != 1:
        raise pytest.UsageError(
            "Expected exactly one file named unit<N>_lab_<bronze|silver|gold>.py "
            f"in {LAB_DIR}; found {len(matches)}."
        )
    return matches[0]


STUDENT_FILE = _find_student_file()
TIER = TIER_FILE.match(STUDENT_FILE.name).group(1)


def expected_line(line: str) -> str:
    count = len(line.replace(" ", "").replace("\n", ""))
    if count % 5 == 0 and count % 7 == 0:
        return line.title()
    if count % 5 == 0:
        return line.upper()
    if count % 7 == 0:
        return line.lower()
    return line


def _normalize(lines: list[str]) -> list[str]:
    cleaned = [line.rstrip() for line in lines]
    while cleaned and not cleaned[0]:
        cleaned.pop(0)
    while cleaned and not cleaned[-1]:
        cleaned.pop()
    return cleaned


def _contains_block(haystack: list[str], needle: list[str]) -> bool:
    size = len(needle)
    return any(haystack[i:i + size] == needle for i in range(len(haystack) - size + 1))


def _compare_key(line: str) -> str:
    """Ignore case and spacing so a transformed line still matches its original."""
    return "".join(line.split()).lower()


EXPECTED_LINES = [expected_line(line) for line in LETTER_TEXT.splitlines()]
EXPECTED_NORM = _normalize(EXPECTED_LINES)

REGISTRY: list[tuple[str, str]] = []
RESULTS: dict[str, bool] = {}


def graded(tier: str):
    """Register a check for a tier and record whether it passed."""
    def decorator(func):
        REGISTRY.append((func.__name__, tier))

        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            if TIER_ORDER.index(tier) > TIER_ORDER.index(TIER):
                pytest.skip(f"{tier} checks are not graded for a {TIER} file")
            try:
                func(*args, **kwargs)
            except BaseException:
                RESULTS[func.__name__] = False
                raise
            RESULTS[func.__name__] = True
        return wrapper
    return decorator


@pytest.fixture
def student(tmp_path, monkeypatch) -> ModuleType:
    """Load the student's module inside a temporary folder that holds the input file."""
    (tmp_path / INPUT_NAME).write_text(LETTER_TEXT, encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    spec = importlib.util.spec_from_file_location("student_lab", STUDENT_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@graded("bronze")
def test_bronze_main_displays_letter(student, capsys):
    student.main()
    shown = _normalize(capsys.readouterr().out.splitlines())
    if TIER == "bronze":
        assert shown == _normalize(LETTER_TEXT.splitlines()), (
            "main() should print the letter exactly as written in holiday_letter.txt"
        )
    else:
        printed = {_compare_key(line) for line in shown}
        missing = [line for line in LETTER_TEXT.splitlines() if _compare_key(line) not in printed and line.strip()]
        assert not missing, f"main() did not print these letter lines: {missing}"


@graded("silver")
def test_silver_transform_line_rules(student):
    for line in LETTER_TEXT.splitlines() + EXTRA_CASES:
        actual = student.transform_line(line)
        assert actual == expected_line(line), f"transform_line({line!r}) returned {actual!r}"


@graded("silver")
def test_silver_main_prints_transformed_letter(student, capsys):
    student.main()
    shown = _normalize(capsys.readouterr().out.splitlines())
    assert _contains_block(shown, EXPECTED_NORM), (
        "main() should print every line of the letter after transform_line()"
    )


@graded("gold")
def test_gold_writes_transformed_file(student, tmp_path):
    student.main()
    output = tmp_path / OUTPUT_NAME
    assert output.exists(), f"{OUTPUT_NAME} was not created"
    written = _normalize(output.read_text(encoding="utf-8").splitlines())
    assert written == EXPECTED_NORM, f"{OUTPUT_NAME} does not match the transformed letter"


def _write_autograde_result(path: Path, required: list[str]) -> None:
    """Write results in the CS++ grading format: one test entry per required check."""
    points_per_check = TIER_MAX[TIER] / len(required)
    tests = []
    for name in required:
        passed = RESULTS.get(name, False)
        tests.append({
            "name": name,
            "status": "pass" if passed else "fail",
            "score": points_per_check if passed else 0,
            "message": "",
            "test_code": f"pytest {name}",
            "filename": "",
            "line_no": 0,
            "duration": 0,
        })
    result = {"version": 1, "status": "pass", "max_score": TIER_MAX[TIER], "tests": tests}
    path.write_text(json.dumps(result), encoding="utf-8")


def test_final_grade():
    """Defined last, so it runs after the checks above and reports the grade."""
    required = [name for name, tier in REGISTRY if TIER_ORDER.index(tier) <= TIER_ORDER.index(TIER)]
    passed = sum(RESULTS.get(name, False) for name in required)
    grade = TIER_MAX[TIER] * passed / len(required)
    print(f"\n{STUDENT_FILE.name}: {passed}/{len(required)} checks passed -> grade {grade:.1f}/{TIER_MAX[TIER]}")
    result_path = os.environ.get("AUTOGRADE_RESULT_PATH")
    if result_path:
        _write_autograde_result(Path(result_path), required)
    assert passed == len(required), (
        f"Grade: {grade:.1f}/{TIER_MAX[TIER]} ({passed}/{len(required)} checks passed)"
    )
