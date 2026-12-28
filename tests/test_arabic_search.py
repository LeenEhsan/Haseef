import pytest

from Backend.routes.drug_records import ar_normalize


@pytest.mark.parametrize(
    ("first", "second"),
    [
        ("أحمد", "احمد"),
        ("إيمان", "ايمان"),
        ("فاطمة", "فاطمه"),
        ("منى", "مني"),
        ("مُحَمَّد", "محمد"),
        ("  Riyadh   Clinic ", "riyadh clinic"),
    ],
)
def test_spelling_variants_match(first, second):
    assert ar_normalize(first) == ar_normalize(second)
