from plates import is_valid

def test_valid():
    assert is_valid("CS50") == True
    assert is_valid("AAA222") == True
    assert is_valid("AB") == True

def test_length():
    assert is_valid("A") == False
    assert is_valid("ABCDEFG") == False

def test_start_letters():
    assert is_valid("1ABC") == False
    assert is_valid("A1") == False

def test_invalid_characters():
    assert is_valid("CS50!") == False
    assert is_valid("PI3.14") == False
    assert is_valid("HEL LO") == False

def test_number_placement():
    assert is_valid("AA22AA") == False
    assert is_valid("A2A2") == False


def test_zero():
    assert is_valid("CS05") == False
