import functools
import http.server
import threading
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    """Suprime logs HTTP no terminal para manter a saída do pytest limpa."""

    def log_message(self, format, *args):
        pass


@pytest.fixture(scope="session")
def base_url():
    """Inicia um servidor HTTP local servindo a pasta app/ durante a suíte."""
    app_dir = Path(__file__).resolve().parent / "app"
    handler = functools.partial(QuietHandler, directory=str(app_dir))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]

    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    yield f"http://127.0.0.1:{port}"

    server.shutdown()
    server.server_close()


@pytest.fixture
def driver():
    """Cria e encerra a sessão do Chrome automaticamente via Selenium Manager."""
    options = Options()
    options.add_argument("--window-size=1280,800")
    # Descomente a linha abaixo para executar sem abrir a janela do navegador:
    # options.add_argument("--headless=new")

    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()