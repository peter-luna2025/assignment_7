import pytest
from um import count


def test_single_um():
    assert count("um") == 1
    assert count("Um") == 1
    assert count("UM") == 1


def test_multiple_um():
    assert count("um um um") == 3
    assert count("Um, um. UM!") == 3


def test_um_as_part_of_word():
    assert count("yummy") == 0
    assert count("album") == 0
    assert count("umbrella") == 0
    assert count("scrum") == 0


def test_um_with_punctuation():
    assert count("um,") == 1
    assert count("um.") == 1
    assert count("um?") == 1
    assert count("um!") == 1


def test_um_in_sentence():
    assert count("Um, I think um maybe um yes.") == 3


def test_no_um():
    assert count("hello world") == 0
    assert count("") == 0
    assert count("this is amazing") == 0
