from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def test_exibe_notificacao_assincrona_ao_adicionar(driver, base_url):
    driver.get(base_url)
    wait = WebDriverWait(driver, 5)

    driver.find_element(By.ID, "task-input").send_keys("Configurar testes E2E")
    driver.find_element(By.ID, "add-task-btn").click()

    # Espera explícita: aguarda o toast ficar visível sem usar time.sleep()
    toast = wait.until(EC.visibility_of_element_located((By.ID, "toast-message")))
    assert toast.text == "Tarefa adicionada com sucesso!"


def test_filtrar_tarefas_pendentes_e_concluidas(driver, base_url):
    driver.get(base_url)
    wait = WebDriverWait(driver, 5)

    campo = driver.find_element(By.ID, "task-input")
    botao = driver.find_element(By.ID, "add-task-btn")

    campo.send_keys("Criar documentação")
    botao.click()
    campo.send_keys("Executar suíte de testes")
    botao.click()

    # Conclui a primeira tarefa e aguarda a atualização da notificação
    driver.find_elements(By.CSS_SELECTOR, ".btn-complete")[0].click()
    wait.until(
        EC.text_to_be_present_in_element((By.ID, "toast-message"), "Tarefa concluída!")
    )

    # Valida filtro de concluídas
    driver.find_element(By.ID, "filter-done").click()
    titulos_concluidas = [
        el.text for el in driver.find_elements(By.CSS_SELECTOR, ".task-title")
    ]
    assert titulos_concluidas == ["Criar documentação"]

    # Valida filtro de pendentes
    driver.find_element(By.ID, "filter-pending").click()
    titulos_pendentes = [
        el.text for el in driver.find_elements(By.CSS_SELECTOR, ".task-title")
    ]
    assert titulos_pendentes == ["Executar suíte de testes"]