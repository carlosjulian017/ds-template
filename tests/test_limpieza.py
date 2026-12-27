from plantilla_ds.limpieza import limpiar_texto


def test_limpiar_texto():
    assert limpiar_texto(" Bogotá ") == "bogotá"


def test_mantener_texto():
    assert limpiar_texto("medellin") == "medellin"
