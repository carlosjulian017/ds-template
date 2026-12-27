from ds_template.cleaning import clean_text


def test_clean_text():
    assert clean_text(" Bogotá ") == "bogotá"


def test_keep_clean_text():
    assert clean_text("medellin") == "medellin"
