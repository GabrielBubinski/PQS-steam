from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


URL_CATALOGO = "https://store.steampowered.com/search/"


def test_CT05_Filtro_por_genero_Acao(navegador):
    espera = WebDriverWait(navegador, 30)
    navegador.get(URL_CATALOGO)
    espera.until(
        EC.presence_of_element_located((By.ID, "search_resultsRows"))
    )
    primeiro_resultado = espera.until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, "#search_resultsRows a.search_result_row")
        )
    )
    filtro_acao = espera.until(
        EC.element_to_be_clickable(
            (
                By.CSS_SELECTOR,
                ".tab_filter_control_row[data-param='tags'][data-value='19']",
            )
        )
    )
    filtro_acao.click()
    espera.until(EC.staleness_of(primeiro_resultado))

    espera.until(
        EC.presence_of_element_located(
            (
                By.CSS_SELECTOR,
                ".tab_filter_control_row.checked[data-param='tags'][data-value='19']",
            )
        )
    )
    resultados = espera.until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "#search_resultsRows a.search_result_row")
        )
    )

    assert resultados, "Nenhum jogo foi exibido após aplicar o filtro Ação."
