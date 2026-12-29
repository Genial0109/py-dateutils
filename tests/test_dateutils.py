from dateutils import is_leap_year


def test_ordinary_leap_year():
    assert is_leap_year(2024)


def test_century_years():
    assert not is_leap_year(1900)
    assert is_leap_year(2000)
    assert not is_leap_year(2100)
