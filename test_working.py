import pytest
from working import convert


# -------------------------
# Valid conversions
# -------------------------


def test_valid_times():
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"
    assert convert("10 PM to 8 AM") == "22:00 to 08:00"
    assert convert("12 AM to 12 PM") == "00:00 to 12:00"
    assert convert("12 PM to 12 AM") == "12:00 to 00:00"
    assert convert("1:30 PM to 2:45 PM") == "13:30 to 14:45"


# -------------------------
# Invalid separators
# -------------------------


def test_invalid_separator():
    with pytest.raises(ValueError):
        convert("9 AM - 5 PM")
    with pytest.raises(ValueError):
        convert("9 AM until 5 PM")
    with pytest.raises(ValueError):
        convert("9 AM 5 PM")


# -------------------------
# Missing AM/PM
# -------------------------


def test_missing_meridian():
    with pytest.raises(ValueError):
        convert("9 to 5 PM")
    with pytest.raises(ValueError):
        convert("9 AM to 5")
    with pytest.raises(ValueError):
        convert("10 to 11")


# -------------------------
# Non-numeric hour/minute
# -------------------------


def test_non_numeric():
    with pytest.raises(ValueError):
        convert("nine AM to 5 PM")
    with pytest.raises(ValueError):
        convert("9:xx AM to 5 PM")
    with pytest.raises(ValueError):
        convert("9 AM to 5:yy PM")


# -------------------------
# Invalid hour/minute ranges
# -------------------------


def test_invalid_ranges():
    with pytest.raises(ValueError):
        convert("0 AM to 5 PM")  # hour < 1
    with pytest.raises(ValueError):
        convert("13 AM to 5 PM")  # hour > 12
    with pytest.raises(ValueError):
        convert("9:60 AM to 5 PM")  # minute > 59
    with pytest.raises(ValueError):
        convert("9:-1 AM to 5 PM")  # negative minute


# -------------------------
# Invalid meridian
# -------------------------


def test_invalid_meridian():
    with pytest.raises(ValueError):
        convert("9 XM to 5 PM")
    with pytest.raises(ValueError):
        convert("9 AM to 5 QM")


# -------------------------
# Malformed input
# -------------------------


def test_malformed():
    with pytest.raises(ValueError):
        convert("9AMto5PM")
    with pytest.raises(ValueError):
        convert("9AM to5PM")
    with pytest.raises(ValueError):
        convert("9 AM to5PM")
    with pytest.raises(ValueError):
        convert("to 5 PM")
    with pytest.raises(ValueError):
        convert("9 AM to")
