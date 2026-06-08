from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto('https://www.hashtagtreinamentos.com/curso-python', wait_until='networkidle')
    print('title=', page.title())
    print('url=', page.url)
    for selector in ['input[placeholder="*Seu nome e sobrenome"]', 'input[placeholder="*Seu melhor e-mail"]', 'button#_form_8834_submit']:
        locator = page.locator(selector)
        print(selector, 'count=', locator.count(), 'visible=', locator.first.is_visible() if locator.count() else 'no locator')
    visible_inputs = page.query_selector_all('input:visible')
    print('visible inputs count=', len(visible_inputs))
    for i, input_el in enumerate(visible_inputs[:20]):
        print(i, {
            'type': input_el.get_attribute('type'),
            'name': input_el.get_attribute('name'),
            'id': input_el.get_attribute('id'),
            'placeholder': input_el.get_attribute('placeholder'),
        })
    browser.close()
