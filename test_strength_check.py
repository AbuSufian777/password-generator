from strength_check import check_strength


def test_weak_common_password():
    result = check_strength("password123")
    assert result["label"] == "Weak"
    assert "common password" in result["problems"]


def test_medium_password():
    result = check_strength("Study2026")
    assert result["label"] == "Medium"
    assert result["checks"]["has_uppercase"] is True
    assert result["checks"]["has_symbol"] is False


def test_strong_password():
    result = check_strength("River#Moon42Sky")
    assert result["label"] == "Strong"
    assert result["score"] >= 5


def test_sequence_and_repeat():
    assert "easy sequence" in check_strength("abcd1234A!")["problems"]
    assert "easy sequence" in check_strength("dcba4321A!")["problems"]
    assert "easy sequence" in check_strength("poiuytrewqA1!")["problems"]
    assert "repeated character" in check_strength("Moonnn42#Sky")["problems"]
    assert "easy sequence" in check_strength("zxcv1234A!")["problems"]
    assert "easy sequence" in check_strength("vbnm1234A!")["problems"]


def test_invalid_input():
    for bad in ["", 12345, None]:
        try:
            check_strength(bad)
        except (TypeError, ValueError):
            pass
        else:
            raise AssertionError(f"expected error for {bad!r}")


if __name__ == "__main__":
    test_weak_common_password()
    test_medium_password()
    test_strong_password()
    test_sequence_and_repeat()
    test_invalid_input()
    print("All strength_check tests passed.")
