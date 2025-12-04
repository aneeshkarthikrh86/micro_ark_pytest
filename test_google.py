from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_google_search(browser):
    browser.get("https://www.google.com")

    # Accept cookies popup (if present)
    try:
        print("Hello aneesh")
        agree = WebDriverWait(browser, 5).until(
            EC.element_to_be_clickable((By.XPATH, "//button//*[contains(text(),'Accept')]"))
        )
        agree.click()
    except:
        pass  # Popup not present

    # Locate search box
    search_box = browser.find_element(By.NAME, "q")
    search_box.send_keys("Selenium Python")
    search_box.submit()

    # Wait until search results page loads
    WebDriverWait(browser, 10).until(EC.title_contains("Selenium"))

    # Assertion
    assert "Selenium" in browser.title
