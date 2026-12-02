from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


NOME_JOGO = "Grand Theft Auto V Enhanced"
URL_LOJA = "https://store.steampowered.com/"


def test_CT07_Exibicao_dos_detalhes_do_produto(navegador):
    espera = WebDriverWait(navegador, 30)
    navegador.get(URL_LOJA)

    campo_pesquisa = espera.until(
        EC.visibility_of_element_located((By.NAME, "term"))
    )
    campo_pesquisa.send_keys(NOME_JOGO, Keys.ENTER)
    resultados = espera.until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "#search_resultsRows a.search_result_row")
        )
    )
    assert resultados, "A pesquisa não apresentou resultados."
    titulo_resultado = resultados[0].find_element(
        By.CSS_SELECTOR, ".search_name .title"
    ).text.strip()
    assert titulo_resultado == NOME_JOGO

    id_jogo = resultados[0].get_attribute("data-ds-appid")
    resultados[0].click()

    titulo = espera.until(
        EC.visibility_of_element_located((By.ID, "appHubAppName"))
    )
    assert titulo.text.strip() == NOME_JOGO
    assert f"/app/{id_jogo}/" in navegador.current_url

    descricao = espera.until(
        EC.visibility_of_element_located((By.ID, "game_area_description"))
    )
    assert descricao.text.strip(), "A descrição do jogo está vazia."

    galeria = espera.until(
        EC.visibility_of_element_located((By.ID, "game_highlights"))
    )
    midias = espera.until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "#game_highlights img, #game_highlights video")
        )
    )
    assert galeria.is_displayed(), "A galeria de mídia não está visível."
    assert midias, "A página não apresenta capturas de tela nem vídeos."
