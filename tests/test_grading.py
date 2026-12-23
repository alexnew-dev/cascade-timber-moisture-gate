from grading import passes_grade

def test_under_limit():
    assert passes_grade(12, 19) is True

def test_over_limit():
    assert passes_grade(21, 19) is False

def test_at_limit():
    assert passes_grade(19, 19) is True
