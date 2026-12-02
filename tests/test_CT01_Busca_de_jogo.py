from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


NOME_JOGO = "Clive Barker's Hellraiser: Revival"
URL_LOJA = "https://store.steampowered.com/"


def test_CT01_Busca_de_jogo(navegador):
    espera = WebDriverWait(navegador, 30)
    navegador.get(URL_LOJA)

    campo_pesquisa = espera.until(
        EC.visibility_of_element_located((By.NAME, "term"))
    )
    campo_pesquisa.clear()
    campo_pesquisa.send_keys(NOME_JOGO, Keys.ENTER)
    resultados = espera.until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "#search_resultsRows a.search_result_row")
        )
    )

    assert resultados, "A pesquisa não apresentou resultados."
    titulo = resultados[0].find_element(
        By.CSS_SELECTOR, ".search_name .title"
    ).text.strip()
    assert titulo == NOME_JOGO
