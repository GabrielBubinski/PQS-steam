from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


URL_JOGO = "https://store.steampowered.com/app/1091500/"


def test_CT08_Exibicao_dos_requisitos_de_sistema(navegador):
    espera = WebDriverWait(navegador, 30)
    navegador.get(URL_JOGO)

    requisitos = espera.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, ".game_area_sys_req.sysreq_content.active")
        )
    )
    minimos = requisitos.find_element(
        By.CSS_SELECTOR, ".game_area_sys_req_leftCol"
    )

    assert requisitos.is_displayed()
    assert minimos.text.strip(), "Os requisitos mínimos não foram exibidos."

    recomendados = requisitos.find_elements(
        By.CSS_SELECTOR, ".game_area_sys_req_rightCol"
    )
    if recomendados:
        assert recomendados[0].text.strip(), (
            "Os requisitos recomendados estão vazios."
        )

    navegador.execute_script(
        "arguments[0].scrollIntoView({block: 'center'});", requisitos
    )
