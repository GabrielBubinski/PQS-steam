from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


URL_JOGO_PAGO = "https://store.steampowered.com/app/1091500/"
NOME_JOGO_PAGO = "Cyberpunk 2077"
XPATH_SUBTOTAL = (
    "(//*[normalize-space()='Total estimado']/following-sibling::*[1])[last()]"
)


def adicionar_jogo_ao_carrinho(navegador, espera):
    navegador.get(URL_JOGO_PAGO)
    botao_adicionar = espera.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, ".game_area_purchase_game a[id^='btn_add_to_cart_']")
        )
    )
    botao_adicionar.click()
    espera.until(
        EC.text_to_be_present_in_element(
            (By.TAG_NAME, "body"), "Adicionado ao carrinho!"
        )
    )
    espera.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//a[contains(., 'Ver o meu carrinho')]")
        )
    ).click()
    espera.until(EC.url_contains("/cart"))


def test_CT11_Checkout_exige_autenticacao(navegador):
    espera = WebDriverWait(navegador, 30)
    adicionar_jogo_ao_carrinho(navegador, espera)

    espera.until(
        lambda driver: NOME_JOGO_PAGO.lower()
        in driver.find_element(By.TAG_NAME, "body").text.lower()
    )
    subtotal = espera.until(
        lambda driver: driver.find_element(By.XPATH, XPATH_SUBTOTAL).text.strip()
    )
    assert subtotal, "O subtotal não foi exibido."
    assert navegador.find_elements(By.CSS_SELECTOR, "a[href*='/login']"), (
        "A opção de login ou cadastro não foi exibida."
    )

    checkout = espera.until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "(//button[contains(., 'Continuar para o pagamento')])[last()]",
            )
        )
    )
    checkout.click()
    espera.until(EC.url_contains("/login/"))
    campo_senha = espera.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "input[type='password']")
        )
    )
    assert campo_senha.is_displayed(), "A tela de login não foi exibida."
    indicador_carrinho = navegador.find_element(
        By.CSS_SELECTOR, "a[href*='/cart']"
    )
    assert "1" in indicador_carrinho.text, "O item não permaneceu no carrinho."
