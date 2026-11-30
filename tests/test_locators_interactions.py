from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select


def test_adicionar_tarefa_valida(driver, base_url):
    driver.get(base_url)

    # Localização por ID e preenchimento de formulário
    driver.find_element(By.ID, "task-input").send_keys("Estudar Selenium WebDriver")
    Select(driver.find_element(By.ID, "priority-select")).select_by_value("alta")
    driver.find_element(By.ID, "add-task-btn").click()

    # Validação da renderização na lista via seletor CSS
    items = driver.find_elements(By.CSS_SELECTOR, "#task-list .task-item")
    assert len(items) == 1
    assert "Estudar Selenium WebDriver" in items[0].text
    assert "Alta" in items[0].text
    assert driver.find_element(By.ID, "task-counter").text == "1 pendente(s) | 0 concluída(s)"


def test_rejeitar_tarefa_vazia(driver, base_url):
    driver.get(base_url)

    driver.find_element(By.ID, "task-input").send_keys("   ")
    driver.find_element(By.ID, "add-task-btn").click()

    error = driver.find_element(By.ID, "error-message")
    assert error.is_displayed()
    assert error.text == "Informe uma descrição para a tarefa."
    assert len(driver.find_elements(By.CSS_SELECTOR, "#task-list .task-item")) == 0


def test_rejeitar_tarefa_duplicada(driver, base_url):
    driver.get(base_url)

    campo = driver.find_element(By.ID, "task-input")
    botao = driver.find_element(By.ID, "add-task-btn")

    campo.send_keys("Revisar código")
    botao.click()

    campo.send_keys("revisar código")
    botao.click()

    error = driver.find_element(By.ID, "error-message")
    assert error.is_displayed()
    assert error.text == "Esta tarefa já foi cadastrada."
    assert len(driver.find_elements(By.CSS_SELECTOR, "#task-list .task-item")) == 1