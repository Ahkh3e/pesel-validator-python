"""Polish PESEL validation and decoding."""
from datetime import date

__all__ = ["validate_pesel"]

_WEIGHTS = (1, 3, 7, 9, 1, 3, 7, 9, 1, 3)
_CENTURY = {0: 1900, 1: 2000, 2: 2100, 3: 2200, 4: 1800}


def validate_pesel(value):
    s = value.replace(" ", "")
    if not s.isdigit() or len(s) != 11:
        return {"valid": False, "reason": "must be 11 digits"}
    nums = [int(c) for c in s]
    check = (10 - sum(n * w for n, w in zip(nums, _WEIGHTS)) % 10) % 10
    if check != nums[10]:
        return {"valid": False, "reason": "check digit does not match", "expected_check": check}
    month_raw = nums[2] * 10 + nums[3]
    century = _CENTURY.get(month_raw // 20)
    month = month_raw % 20
    try:
        born = date(century + nums[0] * 10 + nums[1], month, nums[4] * 10 + nums[5])
    except (ValueError, TypeError):
        return {"valid": False, "reason": "not a real calendar date"}
    return {"valid": True, "reason": None, "birth_date": born.isoformat(), "sex": "M" if nums[9] % 2 else "F"}
