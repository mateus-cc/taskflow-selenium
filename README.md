# TaskFlow — Testes Automatizados E2E com Selenium e Python

Projeto prático desenvolvido para demonstrar o uso do **Selenium WebDriver** (versão 4) aliado ao **Pytest** em testes automatizados ponta a ponta (E2E) de uma aplicação web.

## Recursos demonstrados
- **Locators e Interações** (`By.ID`, `By.CSS_SELECTOR`, `Select`, `send_keys`, `click`)
- **Explicit Waits** (`WebDriverWait` + `expected_conditions`)
- **Page Object Model (POM)** (`pages/task_page.py`)
- **Selenium Manager** (gerenciamento automático do ChromeDriver)

## Como executar
```bash
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
pytest -v