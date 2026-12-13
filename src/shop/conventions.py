"""Every browser test states its case ID and risk, so the report can be read by risk."""

import re

RISKS = ("high", "medium", "low")
_CASE_ID = re.compile(r"[A-Z]{3,4}-\d{3}")


def problems(cases: list[tuple[str, tuple[object, ...] | None]]) -> list[str]:
    """Check `(test name, arguments of its case marker)` pairs.

    A test name appears once per browser with the same marker, so identical pairs are one test.
    """
    found: list[str] = []
    owners: dict[str, str] = {}
    for name, args in sorted(set(cases), key=str):
        if args is None or len(args) != 2:
            found.append(f"{name}: needs @pytest.mark.case(id, risk)")
            continue
        case_id, risk = str(args[0]), str(args[1])
        if not _CASE_ID.fullmatch(case_id):
            found.append(f"{name}: case ID {case_id!r} is not like ABC-001")
        if risk not in RISKS:
            found.append(f"{name}: risk {risk!r} is not one of {', '.join(RISKS)}")
        if owners.setdefault(case_id, name) != name:
            found.append(f"{name}: case ID {case_id} is already used by {owners[case_id]}")
    return found
