import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self):
        ###ver de donde se saca el driver
        self.driver = context.driver

    def click_element(self, xpath):
        element = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, xpath))
        )
        element.click()

#retorna el texto de un elemento
    def get_text(self, xpath):
        element = WebDriverWait(self.driver, 4).until(
            EC.visibility_of_element_located((By.XPATH, xpath))
        )
        return element.text

    def get_attribute(self, xpath, attribute):
      #retorna el atributo de un elemento
        element = WebDriverWait(self.driver, 3).until(
            EC.presence_of_element_located((By.XPATH, xpath))
        )
        return element.get_attribute(attribute)


    def escribir(self, xpath, text):
      WebDriverWait(self.driver, 10).until(
        EC.presence_of_element_located((By.XPATH, xpath))
        ).send_keys(text)


    def click_element_espera_por_localizado(self, xpath):
        element = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.XPATH, xpath))
        )
        element.click()

    def click_element_espera_explicita(self, xpath):
        time.sleep(5)
        element.click()









