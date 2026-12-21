from __future__ import annotations

import unittest

import pytest
from testseal import Auditor, audit_diff
from testseal.diff import changes_from_sources, make_unified_diff


@pytest.mark.parametrize("patch_only", [False, True])
@pytest.mark.parametrize(
    "parameter,before,after,left,right",
    [("delta", 0.1, 0.001, 1, 1.01), ("places", 2, 6, 1, 1.00001)],
)
def test_not_almost_equal_reports_only_relaxed_comparisons(
    parameter: str,
    before: float,
    after: float,
    left: float,
    right: float,
    patch_only: bool,
) -> None:
    case = unittest.TestCase()
    with pytest.raises(AssertionError):
        case.assertNotAlmostEqual(left, right, **{parameter: before})
    case.assertNotAlmostEqual(left, right, **{parameter: after})

    old = f"def test_value(self):\n    self.assertNotAlmostEqual({left}, {right}, {parameter}={before})\n"
    new = f"def test_value(self):\n    self.assertNotAlmostEqual({left}, {right}, {parameter}={after})\n"

    def scan(old_source: str, new_source: str):
        if patch_only:
            return audit_diff(
                make_unified_diff("tests/test_value.py", old_source, new_source)
            )
        return Auditor().audit(
            [changes_from_sources("tests/test_value.py", old_source, new_source)]
        )

    result = scan(old, new)
    assert result.parse_warnings == []
    assert [finding.rule_id for finding in result.findings] == ["TS004"]
    assert "inequality tolerance relaxed" in result.findings[0].message
    assert scan(new, old).findings == []


def test_not_almost_equal_positional_places_can_be_weakened() -> None:
    result = Auditor().audit(
        [
            changes_from_sources(
                "tests/test_value.py",
                "def test_value(self):\n    self.assertNotAlmostEqual(a, b, 2)\n",
                "def test_value(self):\n    self.assertNotAlmostEqual(a, b, 6)\n",
            )
        ]
    )
    assert [finding.rule_id for finding in result.findings] == ["TS004"]


def test_unrelated_tolerance_calls_are_not_paired() -> None:
    old = "def test_value():\n    assert math.isclose(a, b, rel_tol=0.01)\n"
    new = "def test_value():\n    assert math.isclose(c, d, rel_tol=0.2)\n"
    result = Auditor().audit([changes_from_sources("tests/test_value.py", old, new)])
    assert [finding.rule_id for finding in result.findings] == ["TS001"]


@pytest.mark.parametrize("patch_only", [False, True])
def test_both_widened_tolerances_in_one_call_are_reported(patch_only: bool) -> None:
    old = "def test_value():\n    assert x == pytest.approx(1, abs=0.1, rel=0.2)\n"
    new = old.replace("abs=0.1, rel=0.2", "abs=0.3, rel=0.4")
    path = "tests/test_value.py"
    if patch_only:
        result = audit_diff(make_unified_diff(path, old, new))
    else:
        result = Auditor().audit([changes_from_sources(path, old, new)])
    assert [item.rule_id for item in result.findings] == ["TS004", "TS004"]
    assert {item.message.split()[0] for item in result.findings} == {"abs", "rel"}
    assert len({item.fingerprint for item in result.findings}) == 2
