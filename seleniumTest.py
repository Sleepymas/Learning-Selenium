
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.select import Select


def setup():
    chrome_options = Options()
    chrome_options.add_experimental_option("detach", True)
    driver = webdriver.Chrome(options=chrome_options)
    driver.get("https://www.selenium.dev/selenium/web/web-form.html")
    driver.set_window_size(1920, 1080)
    driver.implicitly_wait(0.5)
    return driver

def teardown(driver):
    driver.quit()

def test_title(driver):
    title = driver.title
    assert title == "Web form"


def test_text_box(driver):
    text_box = driver.find_element(by=By.NAME, value="my-text")
    text_box.send_keys("Selenium")
    text_box_value = text_box.get_attribute("value")
    assert text_box_value == "Selenium", f"expected 'Selenium', but got '{text_box_value}'"

def test_text_box_password(driver):
    text_box_password = driver.find_element(by=By.NAME, value="my-password")
    text_box_password.send_keys("abc123")
    text_box_password_value = text_box_password.get_attribute("value")
    assert text_box_password_value == "abc123", f"expected 'abc123', but got '{text_box_password_value}'"

def test_text_box_large(driver):
    text_box_large = driver.find_element(by=By.NAME, value="my-textarea")
    text_box_large.send_keys("Some text")
    text_box_large_value = text_box_large.get_attribute("value")
    assert text_box_large_value == "Some text", f"expected 'Some text', but got '{text_box_large_value}'"

def test_color_picker(driver):
    drop_down = Select(driver.find_element(by=By.NAME, value="my-select"))
    drop_down.select_by_index(2)
    selected_text = drop_down.first_selected_option.text
    assert selected_text == "Two", f"Expected 'Two' but got '{selected_text}'"
    color_picker = driver.find_element(by=By.NAME, value="my-colors")
    driver.execute_script("arguments[0].value = '#3d477b'; "
                          "arguments[0].dispatchEvent(new Event('input'));",
                          color_picker)
    color = color_picker.get_attribute("value")
    assert color.lower() == "#3d477b", f"Expected '#3d477b' but got '{color}'"

def test_message(driver):
    message = driver.find_element(by=By.ID, value="message")
    text = message.text

def test_submit_form(driver):
    submit_button = driver.find_element(by=By.CSS_SELECTOR, value="button")
    submit_button.click()

def run_tests():
    chrome_driver = setup()
    test_title(chrome_driver)
    test_text_box(chrome_driver)
    test_text_box_password(chrome_driver)
    test_text_box_large(chrome_driver)
    test_color_picker(chrome_driver)
    test_message(chrome_driver)

run_tests()