username = driver.find_element(By.NAME, "email")

password = driver.find_element(By.NAME, "pass")


submit_login_details_btn = driver.find_element(By.XPATH, """//*[@id="login_form"]/div/div[1]/div/div[3]/div/div/div""").click()
time.sleep(6)

captcha = driver.find_element(By.CLASS_NAME, "recaptcha-checkbox-border").click()
time.sleep(5)

