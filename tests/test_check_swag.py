from pages.swag_labs import SwagLabs
import time


def test_check_icon(browser):
    sauce_demo_page = SwagLabs(browser)
    sauce_demo_page.visit()
    time.sleep(3)
    assert sauce_demo_page.exist_icon('div.login_logo')

def test_check_name(browser):
    sauce_demo_page = SwagLabs(browser)
    sauce_demo_page.visit()
    time.sleep(3)
    assert sauce_demo_page.exist_icon('#user-name')

def test_check_pass(browser):
    sauce_demo_page = SwagLabs(browser)
    sauce_demo_page.visit()
    time.sleep(3)
    assert sauce_demo_page.exist_icon('#password')
