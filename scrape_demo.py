from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from config import USERNAME, PASSWORD, HEADLESS
from utils import create_driver, random_sleep
import random
import json
import os

def login(driver, username, password):
    driver.get("https://www.instagram.com/accounts/login/")
    WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.NAME, "username"))
    )
    u = driver.find_element(By.NAME, "username")
    p = driver.find_element(By.NAME, "password")
    u.clear(); u.send_keys(username)
    random_sleep(1, 2)
    p.clear(); p.send_keys(password)
    random_sleep(1, 2)
    p.send_keys(Keys.RETURN)

    try:
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, "//nav"))
        )
        print("✅ Login berhasil")
    except TimeoutException:
        print("❌ Gagal login atau butuh verifikasi (cek akun).")
        raise

def search_hashtag(driver, keyword):
    url = f"https://www.instagram.com/explore/tags/{keyword.lower().lstrip('#')}/"
    driver.get(url)

    try:
        WebDriverWait(driver, 20).until(
            EC.any_of(
                EC.presence_of_element_located((By.TAG_NAME, "article")),
                EC.presence_of_element_located((By.TAG_NAME, "main"))
            )
        )
        print(f"✅ Berhasil buka halaman hashtag #{keyword}")
    except TimeoutException:
        print("⚠️ Gagal menemukan konten hashtag, mungkin Instagram blokir atau layout berubah.")
        return

    random_sleep(2, 4)

def collect_post_links(driver, scrolls=3):
    post_links = set()
    for i in range(scrolls):
        links = driver.find_elements(By.TAG_NAME, "a")
        for a in links:
            href = a.get_attribute("href")
            if href and "/p/" in href:
                post_links.add(href)
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        random_sleep(2,4)
    return list(post_links)

def get_post_data(driver, url):
    driver.get(url)
    data = {"url": url, "username": None, "caption": None, "datetime": None, "posted": None, "hashtags": []}

    # Tunggu artikel muncul
    try:
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "article")))
    except:
        pass

    # Username
    username = None
    try:
        username_el = driver.find_element(By.XPATH, "//span[contains(@class,'_ap3a')]")
        username = username_el.text.strip()
        data["username"] = username
    except:
        data["username"] = None

    # Caption
    try:
        # Ambil semua kandidat xt0psk2
        caption_els = driver.find_elements(By.XPATH, "//span[contains(@class,'xt0psk2')]")
        captions = [el.text.strip() for el in caption_els if el.text.strip()]

        # Filter supaya tidak sama dengan username
        filtered = [c for c in captions if c != username]

        # Pilih caption terpanjang
        if filtered:
            data["caption"] = max(filtered, key=len)
        elif captions:
            data["caption"] = max(captions, key=len)
        else:
            data["caption"] = None
    except:
        data["caption"] = None

    # Waktu posting
    try:
        time_el = driver.find_element(By.XPATH, "//time")
        data["datetime"] = time_el.get_attribute("datetime")
        data["posted"] = time_el.text
    except:
        data["datetime"] = None
        data["posted"] = None

    # Hashtags
    try:
        hashtag_els = driver.find_elements(By.XPATH, "//a[contains(@href, '/explore/tags/')]")
        data["hashtags"] = [h.text for h in hashtag_els if h.text.startswith("#")]
    except:
        data["hashtags"] = []

    return data

def main():
    driver = create_driver(headless=HEADLESS)
    try:
        print("[INFO] Mulai proses login...")
        login(driver, USERNAME, PASSWORD)
        random_sleep(2,4)
        
        keyword = "Demo"
        print(f"[INFO] Cari hashtag: {keyword}")
        search_hashtag(driver, keyword)
        
        print("[INFO] Kumpulkan link postingan...")
        links = collect_post_links(driver, scrolls=4)
        print("Ditemukan", len(links), "link postingan. Contoh 10 pertama:")
        for l in links[:10]:
            print(l)
        
        print("[INFO] Ambil data postingan...")
        posts = []
        for l in links[:5]:
            data = get_post_data(driver, l)
            posts.append(data)
            random_sleep(2,5)

        # simpan hasil ke JSON
        output_file = f"data/results_{keyword.lower()}.json"
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(posts, f, ensure_ascii=False, indent=2)

        print(f"✅ Data berhasil disimpan di {os.path.abspath(output_file)}")

    finally:
        print("[INFO] Tutup browser...")
        driver.quit()

if __name__ == "__main__":
    main()
