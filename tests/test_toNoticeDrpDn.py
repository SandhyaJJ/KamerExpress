import pytest
from pages.toNoticeDrpDn import toNotice

@pytest.mark.order(3)
# @pytest.mark.toNotice
def test_toNoticeDrpDn(page):
	toNotice_obj = toNotice(page)
	toNotice_obj.clickNoticeAllSubMenu() 
	toNotice_obj.allBrandsNotice()