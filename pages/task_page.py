from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


class TaskPage:
    """Page Object Model (POM) para a interface do TaskFlow."""

    TASK_INPUT = (By.ID, "task-input")
    PRIORITY_SELECT = (By.ID, "priority-select")
    ADD_BUTTON = (By.ID, "add-task-btn")
    ERROR_MESSAGE = (By.ID, "error-message")
    TOAST_MESSAGE = (By.ID, "toast-message")
    TASK_COUNTER = (By.ID, "task-counter")
    TASK_TITLES = (By.CSS_SELECTOR, "#task-list .task-title")
    COMPLETE_BUTTONS = (By.CSS_SELECTOR, "#task-list .btn-complete")
    DELETE_BUTTONS = (By.CSS_SELECTOR, "#task-list .btn-delete")

    FILTERS = {
        "all": (By.ID, "filter-all"),
        "pending": (By.ID, "filter-pending"),
        "done": (By.ID, "filter-done"),
    }

    def __init__(self, driver, base_url: str, timeout: int = 5):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, timeout)

    def open(self):
        self.driver.get(self.base_url)

    def add_task(self, title: str, priority: str = "media"):
        input_field = self.driver.find_element(*self.TASK_INPUT)
        input_field.clear()
        input_field.send_keys(title)

        Select(self.driver.find_element(*self.PRIORITY_SELECT)).select_by_value(priority)
        self.driver.find_element(*self.ADD_BUTTON).click()

    def get_error_message(self) -> str:
        element = self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE))
        return element.text

    def wait_for_toast(self) -> str:
        element = self.wait.until(EC.visibility_of_element_located(self.TOAST_MESSAGE))
        return element.text

    def get_task_titles(self) -> list[str]:
        elements = self.driver.find_elements(*self.TASK_TITLES)
        return [el.text for el in elements]

    def complete_task_by_index(self, index: int = 0):
        buttons = self.driver.find_elements(*self.COMPLETE_BUTTONS)
        buttons[index].click()

    def delete_task_by_index(self, index: int = 0):
        buttons = self.driver.find_elements(*self.DELETE_BUTTONS)
        buttons[index].click()

    def filter_by(self, status: str):
        self.driver.find_element(*self.FILTERS[status]).click()

    def get_counter_text(self) -> str:
        return self.driver.find_element(*self.TASK_COUNTER).text