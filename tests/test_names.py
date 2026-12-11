"""Romanized display names for the non-Ukrainian UI."""

import pytest

from custom_components.alerts_energy_outages.names import display_name, transliterate


@pytest.mark.parametrize(
    ("source", "latin"),
    [
        ("Харківська область", "Kharkivska oblast"),
        ("Київ", "Kyiv"),
        ("Бориспільський район", "Boryspilskyi raion"),
        ("Прип’ять", "Prypiat"),
        ("Згурівка", "Zghurivka"),
        ("Їжакевич", "Yizhakevych"),
        ("Яготин", "Yahotyn"),
        ("Юрій Єгоров", "Yurii Yehorov"),
        ("Бучанська громада", "Buchanska hromada"),
        ("Івано-Франківська область", "Ivano-Frankivska oblast"),
        ("АТ «Харківобленерго»", "AT «Kharkivoblenerho»"),
        (
            "ПрАТ «ДТЕК Київські регіональні електромережі»",
            "PrAT «DTEK Kyivski rehionalni elektromerezhi»",
        ),
        ("Test network 2", "Test network 2"),
    ],
)
def test_transliterate(source, latin):
    assert transliterate(source) == latin


def test_ukrainian_ui_keeps_source_name():
    assert display_name("Харків", "uk") == "Харків"
    assert display_name("Харків", "en") == "Kharkiv"
