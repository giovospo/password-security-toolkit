from main import generate_password, check_password


def test_password_length():
    password = generate_password(24)
    assert len(password) == 24


def test_password_security():
    password = generate_password(24)
    checks = check_password(password)

    assert all(checks.values())


def test_multiple_password_lengths():
    for length in [16, 24, 32, 64]:
        password = generate_password(length)

        assert len(password) == length
        assert all(check_password(password).values())