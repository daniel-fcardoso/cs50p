from um import count
import pytest


def test_basic():
    assert count("um") == 1
    assert count("um um") == 2


def test_case_insensitive():
    assert count("Um UM um") == 3


def test_punctuation():
    assert count("Um, thanks, um.") == 2
    assert count("um! um? um.") == 3


def test_not_part_of_word():
    assert count("album") == 0
    assert count("yummy") == 0
    assert count("human") == 0


def test_no_space_required():
    assert count("um,um.um!um") == 4


def test_empty():
    assert count("") == 0
