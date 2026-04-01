from playwright.sync_api import sync_playwright

def iniciar_navegador():
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()
    return playwright, browser, page