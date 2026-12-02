from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


URL_LOJA = "https://store.steampowered.com/"


def test_CT03_Busca_por_termo_inexistente(navegador):
    espera = WebDriverWait(navegador, 30)
    navegador.get(URL_LOJA)

    campo_pesquisa = espera.until(
        EC.visibility_of_element_located((By.NAME, "term"))
    )
    campo_pesquisa.send_keys("lçkajsdfçlkads", Keys.ENTER)
    espera.until(EC.url_contains("/search"))
    contagem = espera.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".search_results_count"))
    )
    espera.until(lambda driver: "resultados correspondem" in contagem.text.lower())

    resultados = navegador.find_elements(
        By.CSS_SELECTOR, "#search_resultsRows a.search_result_row"
    )
    mensagem = contagem.text.lower()

    assert not resultados or "0 resultados" in mensagem
