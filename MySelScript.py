from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_open_google():
    # Initialize the Chrome driver
    driver = webdriver.Chrome()
    
    try:
        # Navigate to Google
        driver.get("https://www.google.com")
        
        # Wait for the search box to be present (indicating page loaded)
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.NAME, "q"))
        )
        
        print("Google page opened successfully!")
        
        # Optional: You can add more test steps here
        
    finally:
        # Close the browser
        driver.quit()

if __name__ == "__main__":
    test_open_google()