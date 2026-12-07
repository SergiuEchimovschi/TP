
from arsenal.web.client import exista


def test_exista():
    assert exista("https://example.com/")


def test_lipsa():
    assert not exista("https://example.com/zzz")
