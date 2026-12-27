import pytest

from ds_template.metrics import average_ticket


def test_empty_sales_raises_error():
    with pytest.raises(ValueError):
        average_ticket([])


def test_get_average():
    assert average_ticket([2]) == 2


def test_get_average_2():
    assert average_ticket([2, 3]) == 2.5
