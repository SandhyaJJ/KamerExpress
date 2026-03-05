import pytest
from pages.productsDropDown import products

@pytest.mark.order(2)
# @pytest.mark.products
def test_ProductsDropDown(page):
	product_obj = products(page)
	product_obj.clickProductsAllSubMenu()
	product_obj.actionsPrdcts()