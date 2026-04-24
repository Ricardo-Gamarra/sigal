from playwright.sync_api import sync_playwright
from funcoes_sigal import descriptografar


credenciais = (descriptografar("senha_teste.key", "senha_teste.enc"))


with sync_playwright () as p:
    navegador = p.chromium.connect_over_cdp(endpoint_url="http://127.0.0.1:9222")
    #navegador = p.chromium.launch (headless=False, channel="msedge") # headless ESTA LINHA É CASO QUEIRA EXECUTAR EM JANELA ANONIMA, IRÁ PEDIR O MFA.
    navegador_context = navegador.contexts[0]

    abas_abertas = navegador_context.pages

    page = abas_abertas[0]
    page.goto("https://acessologico.caixa/")
    page.locator("#username").fill(credenciais[0])
    page.locator("#password").fill(credenciais[1])
    page.locator("#kc-login").click()
    page.locator("#menuMainDiv > nav > ul.nav.navbar-nav.navbar-left > li:nth-child(7) > a").click()
    page.wait_for_timeout(1000)
    page.locator("#menuMainDiv > nav > ul.nav.navbar-nav.navbar-left > li.dropdown.hidden-xs.hidden-sm.open > ul > li:nth-child(3) > a").click()
    page.wait_for_timeout(1000)
    page.locator('#tab-1091-btnInnerEl').click()
    page.wait_for_timeout(3000)
    page.locator("#resultsSearchField-inputEl").fill("CAIXA - PROCESS")
    page.wait_for_timeout(3000)
    page.locator("#ext-gen1251").click()
    page.wait_for_timeout(5000)
      
    tabela = page.locator("#gridview-1069")  # ajuste para o ID real
    tabela.screenshot(path="tabela1_completa.png")

    tabela2 = page.locator("#resultsGrid")  # ajuste para o ID real
    tabela2.screenshot(path="tabela2_completa.png")
    
 

    print("navegou")