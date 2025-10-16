import random
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.expected_conditions import staleness_of
from test_auth import BASE_URL
from time import sleep

def login(driver, username="Aishwarya", password="1234"):
    """Logs into the app."""
    driver.get(f"{BASE_URL}/login")

    # Wait for username field to be visible
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.NAME, "username"))
    )

    driver.find_element(By.NAME, "username").send_keys(username)
    driver.find_element(By.NAME, "password").send_keys(password)
    driver.find_element(By.XPATH, "//button[text()='Login']").click()

    # Wait until dashboard is loaded
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "dashboard"))
    )

def test_add_event(driver):
    """Test adding a new event."""
    login(driver)  # Ensure we are logged in

    driver.get(f"{BASE_URL}/events")

    # Wait for the event input field to be clickable
    event_input = WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable((By.NAME, "event_name"))
    )

    # Enter event name
    event_name = f"Sample Event {random.randint(1000,9999)}"
    event_input.clear()
    event_input.send_keys(event_name)

    # Enter date
    date_input = driver.find_element(By.NAME, "event_date")
    date_input.clear()
    date_input.send_keys("12-10-2025")
    date_input.send_keys(Keys.ENTER)

    # Click Add Event button
    add_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[text()='Add Event']"))
    )
    add_button.click()

     # Custom wait for table update (dynamic JS fix)
    try:
        WebDriverWait(driver, 15).until(
            lambda d: any(event_name in row.text for row in d.find_elements(By.XPATH, "//table[@id='eventsTable']//tr"))
        )
    except TimeoutException:
        raise AssertionError(f"Event '{event_name}' not found in events table after 15s")

    # Final assertion
    table_text = driver.find_element(By.ID, "eventsTable").text
    assert event_name in table_text, f"Event '{event_name}' not present in table text."




#Delete button in event page
def login(driver, username="Aishwarya", password="1234"):
    """Logs into the app."""
    driver.get(f"{BASE_URL}/login")

    # Wait for username field to be visible
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.NAME, "username"))
    )

    driver.find_element(By.NAME, "username").send_keys(username)
    driver.find_element(By.NAME, "password").send_keys(password)
    driver.find_element(By.XPATH, "//button[text()='Login']").click()

    # Wait until dashboard is loaded
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "dashboard"))
    )
    
    
    
def test_delete_event(driver):
    # Login first
    login(driver)

    #  Go to events page
    driver.get(f"{BASE_URL}/events")
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "eventsTable")))
    
    delete_buttons = driver.find_elements(By.CLASS_NAME,"delete-btn")
    if not delete_buttons:
        raise Exception("No delete buttons found")
    
    first_row = driver.find_element(By.XPATH,"//table[@id='eventsTable']/tbody/tr[1]/td[1]")
    event_name = first_row.text
    
    delete_buttons[0].click()
    
    try:
     WebDriverWait(driver, 5).until(EC.alert_is_present())
     alert = driver.switch_to.alert
     alert.accept()
    except TimeoutException:
     raise Exception("Delete confirmation alert did not appear")
    
    WebDriverWait(driver, 10).until(
    lambda d: event_name not in d.find_element(By.ID, "eventsTable").text)
    
    table_text = driver.find_element(By.ID, "eventsTable").text
    assert event_name not in table_text