import pytest
from numb3rs import validate  


# -------------------------
# Valid IPv4 addresses
# -------------------------

def test_valid_ips():
    assert validate("0.0.0.0") is True
    assert validate("1.2.3.4") is True
    assert validate("255.255.255.255") is True
    assert validate("192.168.1.1") is True


# -------------------------
# Incorrect number of octets
# -------------------------

def test_invalid_octet_count():
    assert validate("1.2.3") is False
    assert validate("1.2.3.4.5") is False
    assert validate("") is False


# -------------------------
# Non-numeric octets
# -------------------------

def test_non_numeric():
    assert validate("a.b.c.d") is False
    assert validate("1.two.3.4") is False
    assert validate("1.2.3.x") is False
    assert validate("1..3.4") is False   # empty octet


# -------------------------
# Leading zeros
# -------------------------

def test_leading_zeros():
    assert validate("01.2.3.4") is False
    assert validate("1.02.3.4") is False
    assert validate("1.2.003.4") is False
    assert validate("00.0.0.0") is False


# -------------------------
# Out-of-range values
# -------------------------

def test_out_of_range():
    assert validate("256.1.1.1") is False
    assert validate("1.256.1.1") is False
    assert validate("1.1.256.1") is False
    assert validate("1.1.1.256") is False
    assert validate("-1.1.1.1") is False


# -------------------------
# Mixed invalid cases
# -------------------------

def test_mixed_invalid():
    assert validate("300.abc.1.1") is False
    assert validate("1.1.1.") is False
    assert validate(".1.1.1") is False
    assert validate("1.1.-1.1") is False
