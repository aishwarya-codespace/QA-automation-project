# tests/test_auth.py
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep
BASE_URL = "http://127.0.0.1:5000"


# TEST LOGIN FORM
def test_login_link(driver):
    driver.get(f"{BASE_URL}/login")
    login_link = driver.find_element(By.LINK_TEXT, "Login")
    login_link.click()
    WebDriverWait(driver, 5).until(
        EC.url_contains("login")
    )
    assert "login" in driver.current_url.lower()

def test_register_link_from_login(driver):
    driver.get(f"{BASE_URL}/login")
    sleep(3) 
    register_links = driver.find_elements(By.LINK_TEXT, "Register")
    if len(register_links) > 1:
     register_links[1].click()
    else:
     register_links[0].click()
    
    WebDriverWait(driver, 5).until(
        EC.url_contains("register")
    )
    assert "register" in driver.current_url.lower()
    
    
def test_login_form(driver):
    driver.get(f"{BASE_URL}/login")
    sleep(3) 
    driver.find_element(By.NAME, "username").send_keys("Aishwarya")
    driver.find_element(By.NAME, "password").send_keys("1234")
    driver.find_element(By.XPATH, "//button[text()='Login']").click()
    dashboard = WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.CLASS_NAME, "dashboard"))
    )
    assert dashboard.is_displayed()
    






# TEST REGISTER FORM

def test_register_link(driver):
    driver.get(f"{BASE_URL}/register")
    sleep(3) 
    login_link = driver.find_element(By.LINK_TEXT, "Register")
    login_link.click()
    WebDriverWait(driver, 5).until(
        EC.url_contains("register")
    )
    assert "register" in driver.current_url.lower()




   
def test_login_link_from_register(driver):
    driver.get(f"{BASE_URL}/register")
    sleep(3) 
    login_links = driver.find_elements(By.LINK_TEXT, "Login")
    if len(login_links) > 1:
     login_links[1].click()
    else:
     login_links[0].click()
    
    WebDriverWait(driver, 5).until(
        EC.url_contains("login")
    )
    assert "login" in driver.current_url.lower()   


    
def test_register_form(driver):
    driver.get(f"{BASE_URL}/register")

    # Wait until username input is visible
    username_input = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.NAME, "username"))
    )
    username_input.send_keys("Suman")

    driver.find_element(By.NAME, "email").send_keys("suman@gmail.com")
    driver.find_element(By.NAME, "password").send_keys("8888")

    driver.find_element(By.XPATH, "//button[text()='Register']").click()

    # Wait until URL contains "login" or the login form is visible
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.NAME, "username"))
    )

    # Assert we are on login page
    assert "login" in driver.current_url.lower()






