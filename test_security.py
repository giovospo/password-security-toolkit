from security import analyze
from main import generate_password, check_password
import pytest


def test_empty_password():
    result = analyze('')
    assert result['score'] == 0
    assert result['warnings']


def test_common_password():
    result = analyze('password123')
    assert any('común' in warning for warning in result['warnings'])


def test_sequence():
    result = analyze('Abcdef1234!longpassword')
    assert any('secuencias' in warning for warning in result['warnings'])


def test_repetition():
    assert any('repetidos' in w for w in analyze('AAAa123!zzzzzzzzzz')['warnings'])


def test_generator_meets_checks():
    for length in (16, 24, 64, 128):
        value = generate_password(length)
        assert len(value) == length
        assert all(check_password(value).values())


def test_invalid_length():
    with pytest.raises(ValueError):
        generate_password(10)
