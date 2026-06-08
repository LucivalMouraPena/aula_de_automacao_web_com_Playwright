from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto('https://www.hashtagtreinamentos.com/curso-python', wait_until='networkidle')
    buttons = page.query_selector_all('button')
    print('buttons count', len(buttons))
    for i, btn in enumerate(buttons):
        print(i, {
            'id': btn.get_attribute('id'),
            'type': btn.get_attribute('type'),
            'name': btn.get_attribute('name'),
            'text': btn.inner_text()[:80],
        })
    inputs = [inp for inp in page.query_selector_all('input') if inp.get_attribute('type') == 'submit']
    print('submit inputs', len(inputs))
    for i, inp in enumerate(inputs):
        print(i, {
            'id': inp.get_attribute('id'),
            'name': inp.get_attribute('name'),
            'value': inp.get_attribute('value'),
        })
    browser.close()
