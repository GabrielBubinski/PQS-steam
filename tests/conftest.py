from datetime import datetime
from pathlib import Path

import pytest
from selenium import webdriver


PASTA_EVIDENCIAS = Path(__file__).resolve().parents[1] / "screenshots"


@pytest.fixture
def navegador(request):
    """Cria um Chrome e salva uma evidência ao final do teste"""
    opcoes = webdriver.ChromeOptions()
    opcoes.add_argument("--start-maximized")
    opcoes.add_argument("--lang=pt-BR")

    driver = webdriver.Chrome(options=opcoes)
    try:
        yield driver
    finally:
        PASTA_EVIDENCIAS.mkdir(parents=True, exist_ok=True)
        nome_arquivo = (
            f"{request.node.name}_"
            f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        )
        caminho_evidencia = PASTA_EVIDENCIAS / nome_arquivo
        try:
            if not driver.save_screenshot(str(caminho_evidencia)):
                raise RuntimeError(
                    f"Não foi possível salvar a evidência em {caminho_evidencia}"
                )
            print(f"\nEvidência salva em: {caminho_evidencia}")
        finally:
            driver.quit()
