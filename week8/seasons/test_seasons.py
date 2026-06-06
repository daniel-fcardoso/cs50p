from seasons import convert

def test_convert_valid_date():
    assert isinstance(convert("2000-01-01"), str)

def test_convert_format():
    result = convert("2000-01-01")
    assert result[0].isupper()

def test_convert_has_words():
    result = convert("2000-01-01")
    assert len(result) > 0
