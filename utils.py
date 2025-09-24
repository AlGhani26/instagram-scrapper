import time, random
import geckodriver_autoinstaller
from selenium import webdriver
from selenium.webdriver.firefox.options import Options

def random_sleep(a=2, b=6):
    time.sleep(random.uniform(a, b))

def create_driver(headless=True):
    print("[INFO] Menyiapkan Firefox WebDriver...")
    geckodriver_autoinstaller.install()

    opt = Options()
    if headless:
        opt.add_argument("--headless")
        print("[INFO] Mode headless aktif")
    else:
        print("[INFO] Mode visible (GUI) aktif")

    driver = webdriver.Firefox(options=opt)
    driver.set_window_size(1200, 900)
    return driver
