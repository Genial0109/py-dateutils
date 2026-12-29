from dateutils import is_leap_year


def test_ordinary_leap_year():
    assert is_leap_year(2024)
