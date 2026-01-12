from access import check_access

def test_adult():
    assert check_access(20) == "Access granted"

def test_minor():
    assert check_access(10) == "Access denied"

def test_invalid_low():
    assert check_access(-5) == "Invalid age"

def test_invalid_high():
    assert check_access(150) == "Invalid age"

def test_edge():
    assert check_access(18) == "Access granted"
