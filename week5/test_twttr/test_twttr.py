from twttr import shorten

def test_lowercase():
    assert shorten("twitter") == "twttr"

def test_uppercase():
    assert shorten("TWITTER") == "TWTTR"

def test_mixed():
    assert shorten("TwItTeR") == "TwtTR"

def test_numbers():
    assert shorten("h3ll0") == "h3ll0"

def test_punctuation():
    assert shorten("hello, world!") == "hll, wrld!"

def test_no_vowels():
    assert shorten("rhythm") == "rhythm"
