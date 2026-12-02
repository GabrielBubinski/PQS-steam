from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


URL_LOJA = "https://store.steampowered.com/"


def test_CT02_Sugestoes_automaticas_de_pesquisa(navegador):
    espera = WebDriverWait(navegador, 30)
    navegador.get(URL_LOJA)

    campo_pesquisa = espera.until(
        EC.visibility_of_element_located((By.NAME, "term"))
    )
    campo_pesquisa.send_keys("Cyber")
    espera.until(
        lambda driver: campo_pesquisa.get_attribute("aria-expanded") == "true"
    )
    id_sugestoes = campo_pesquisa.get_attribute("aria-controls")
    sugestoes = espera.until(
        EC.visibility_of_element_located((By.ID, id_sugestoes))
    )
    espera.until(
        lambda driver: "cyberpunk 2077"
        in driver.find_element(By.ID, id_sugestoes).text.lower()
    )

    assert sugestoes.is_displayed(), "O dropdown de sugestões não foi exibido."
    assert "cyberpunk 2077" in sugestoes.text.lower()
