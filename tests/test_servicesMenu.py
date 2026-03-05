import pytest
from pages.servicesMenu import services

@pytest.mark.order(5)
def test_toServicesDrpDn(page):
	services_obj = services(page)
	services_obj.clickServices()