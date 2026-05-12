import pytest 
from selenium import webdriver 
from selenium.webdriver.chrome.service import Service as ChromeService 
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture(params=["Playwright","Selenium","Cypress"])
def  termino_de_busqueda(request):
    return request.params

@pytest.fixture
def browser();
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(ser)