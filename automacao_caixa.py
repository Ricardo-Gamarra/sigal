from playwright.sync_api import sync_playwright
from funcoes_sigal import descriptografar


def executar_automacao():
    credenciais = descriptografar("senha_teste.key", "senha_teste.enc")

    with sync_playwright() as p:
        navegador = p.chromium.connect_over_cdp(
            endpoint_url="http://127.0.0.1:9222"
        )

        contexto = navegador.contexts[0]
        page = contexto.pages[0] if contexto.pages else contexto.new_page()

        page.goto("https://acessologico.caixa/", wait_until="networkidle")

        page.locator("#username").fill(credenciais[0])
        page.locator("#password").fill(credenciais[1])
        page.locator("#kc-login").click()

        page.wait_for_load_state("networkidle")

        page.locator(
            "#menuMainDiv > nav > ul.nav.navbar-nav.navbar-left > li:nth-child(7) > a"
        ).click()

        page.wait_for_timeout(1000)

        page.locator(
            "#menuMainDiv > nav > ul.nav.navbar-nav.navbar-left > "
            "li.dropdown.hidden-xs.hidden-sm.open > ul > li:nth-child(3) > a"
        ).click()

        page.wait_for_timeout(1000)
        page.locator("#tab-1091-btnInnerEl").click()

        page.wait_for_timeout(3000)
        page.locator("#resultsSearchField-inputEl").fill("CAIXA - PROCESS")
        page.wait_for_timeout(3000)
        page.locator("#ext-gen1251").click()

        page.wait_for_timeout(5000)

        page.locator("#gridview-1069").screenshot(
            path="tabela1_completa.png"
        )

        page.locator("#resultsGrid").screenshot(
            path="tabela2_completa.png"
        )

    return "Automação concluída com sucesso"