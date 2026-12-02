import re

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


URL_CATALOGO = "https://store.steampowered.com/search/"


def test_CT04_Ordenacao_por_menor_preco(navegador):
    espera = WebDriverWait(navegador, 30)
    navegador.get(URL_CATALOGO)
    espera.until(
        EC.presence_of_element_located((By.ID, "search_resultsRows"))
    )
    primeiro_resultado = navegador.find_element(
        By.CSS_SELECTOR, "#search_resultsRows a.search_result_row"
    )

    filtro_gratuito = espera.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, ".tab_filter_control_row[data-param='hidef2p']")
        )
    )
    filtro_gratuito.click()
    espera.until(EC.staleness_of(primeiro_resultado))
    espera.until(EC.url_contains("hidef2p=1"))
    primeiro_resultado = espera.until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, "#search_resultsRows a.search_result_row")
        )
    )

    espera.until(
        EC.element_to_be_clickable((By.ID, "sort_by_trigger"))
    ).click()
    espera.until(EC.element_to_be_clickable((By.ID, "Price_ASC"))).click()
    espera.until(EC.staleness_of(primeiro_resultado))
    espera.until(
        lambda driver: driver.find_element(By.ID, "sort_by").get_attribute("value")
        == "Price_ASC"
    )

    resultados = navegador.find_elements(
        By.CSS_SELECTOR, "#search_resultsRows a.search_result_row"
    )
    precos = []
    for resultado in resultados:
        elemento_preco = resultado.find_elements(
            By.CSS_SELECTOR, ".discount_final_price"
        )
        if not elemento_preco:
            continue
        texto = elemento_preco[0].text.strip()
        if "gratuito" in texto.lower() or "free" in texto.lower():
            precos.append(0)
        else:
            valor = re.sub(r"[^\d,.]", "", texto)
            if "," in valor:
                valor = valor.replace(".", "").replace(",", ".")
            if valor:
                precos.append(float(valor))

    assert len(precos) > 1, "Não foram exibidos preços suficientes para ordenar."
    assert precos == sorted(precos), "Os preços não estão em ordem crescente."
