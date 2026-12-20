from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
from pathlib import Path
from selenium.webdriver.chrome.options import Options

options = Options()

profile_path = Path.cwd() / "instagram_chrome_profile"
profile_path.mkdir(exist_ok=True)

options.add_argument("--headless=new")

options.add_argument(f"--user-data-dir={profile_path.resolve()}")

driver = webdriver.Chrome(options=options)

def follow_account(account):
    open_login_page = driver.get(f"https://www.instagram.com/{account}")
    time.sleep(7)
    # time.sleep(2)
    try:
        follow_btn = driver.find_element(By.XPATH, """/html/body/div[1]/div/div/div[2]/div/div/div[1]/div[2]/div[2]/section/main/div/div/header/section[3]/div/div/div/div/div[1]/button""").click()
        time.sleep(2)
        print("Followed : ", account)
    except:
        print("Failed : ", account)

    # time.sleep(3)

def unfollow_account(account):
    open_login_page = driver.get(f"https://www.instagram.com/{account}")
    time.sleep(7)
    # time.sleep(2)
    try:
        options_btn = driver.find_element(By.XPATH, """/html/body/div[1]/div/div/div[2]/div/div/div[1]/div[2]/div[2]/section/main/div/div/header/section[3]/div/div/div/div/div[1]/button""").click()
        time.sleep(2)

        unfollow_btn = driver.find_element(By.XPATH, """/html/body/div[4]/div[2]/div/div[1]/div/div[2]/div/div/div/div/div[2]/div/div/div/div[8]/div[1]/div/div/div[2]/div/div""").click()
        time.sleep(2)

        print("Unfollowed : ", account)
    except:
        print("Failed : ", account)
instagram_users = [
    "cristiano",
    "leomessi",
    "selenagomez",
    "kyliejenner",
    "therock",
    "arianagrande",
    "kimkardashian",
    "beyonce",
    "taylorswift",
    "virat.kohli"
]
# unfollow_account("baysawnt")
for users in instagram_users:
    follow_account(users)

    # time.sleep(3)
# a=input()




