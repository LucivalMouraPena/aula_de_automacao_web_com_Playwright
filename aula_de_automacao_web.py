'''
Automação Web com Playwright, que serve para automatizar tarefas em navegadores, como preencher formulários, 
clicar em botões, navegar entre páginas, etc.'''

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    navegador = p.chromium.launch(headless=False) # headless
    pagina = navegador.new_page()
    pagina.goto("https://www.hashtagtreinamentos.com/curso-python", wait_until="networkidle")
    pagina.wait_for_selector('button#_form_8834_submit', timeout=15000)
    pagina.fill('input[name=firstname]:visible', "Lira")
    pagina.fill('input[name=email]:visible', 'pythonimpressionador@gmail.com')
    pagina.fill('input[name=phone]:visible', '11999999999')
    pagina.click('button#_form_8834_submit')
    pagina.wait_for_timeout(10000)