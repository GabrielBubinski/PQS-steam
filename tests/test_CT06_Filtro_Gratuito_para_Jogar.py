from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


URL_CATALOGO = "https://store.steampowered.com/search/"


def test_CT06_Filtro_Gratuito_para_Jogar(navegador):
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
    filtro_gratuito = espera.until(
        EC.element_to_be_clickable((By.ID, "price_range"))
    )
    filtro_gratuito.send_keys(Keys.HOME, Keys.ENTER)
    espera.until(EC.url_contains("maxprice=free"))
    espera.until(EC.staleness_of(primeiro_resultado))

    assert navegador.find_element(By.ID, "price_range_display").text == "Gratuito"
    resultados = espera.until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "#search_resultsRows a.search_result_row")
        )
    )
    precos = []
    produto_pago = None
    preco_pago = ""
    for resultado in resultados:
        elemento_preco = resultado.find_elements(
            By.CSS_SELECTOR, ".discount_final_price"
        )
        preco = elemento_preco[0].text.strip() if elemento_preco else ""
        precos.append(preco.lower())
        if (
            produto_pago is None
            and "gratuito" not in preco.lower()
            and "free" not in preco.lower()
        ):
            produto_pago = resultado
            preco_pago = preco

    assert precos, "Nenhum produto foi exibido após aplicar o filtro."
    if produto_pago:
        navegador.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", produto_pago
        )
    assert produto_pago is None, (
        "Produto pago exibido no filtro gratuito: "
        f"{produto_pago.find_element(By.CSS_SELECTOR, '.title').text} - {preco_pago}"
    )
