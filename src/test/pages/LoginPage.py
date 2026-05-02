from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
import src.test.library.word_generate as generateWord
import src.test.pages.Objects.excelObjects as excelObjects
from src.test.library.excel_reader import data

class demoLogin:

    def __init__(self, context):
        self.context = context
        # Locators centralizados
        self.locator_email = (By.ID, "input-email")
        self.locator_password = (By.ID, "input-password")
        self.locator_login_button = (By.CSS_SELECTOR, "input[type='submit'][value='Login']")
        self.locator_verificacion = (By.XPATH, "//*[@id='content']/h2[1]")

    def get_data(self):
        return data(self.context.excel, self.context.hoja)

    def click_Login(self):
        try:
            btnLogin = self.context.driver.find_element(*self.locator_login_button)
            btnLogin.click()
            generateWord.send_text("Se da click a Login")
            img_name = generateWord.add_image_to_word(self.context.driver)
            self.context.nameImg.append(img_name)
        except NoSuchElementException:
            print("No se encontró el botón de Login.")
            self.context.driver.close()

    def ingresaEmail(self, datos):
        try:
            correo = self.get_data()[int(datos)-1][excelObjects.columnCorreo]
            txtEmail = self.context.driver.find_element(*self.locator_email)
            txtEmail.send_keys(correo)
            generateWord.send_text("Se ingresa email")
            img_name = generateWord.add_image_to_word(self.context.driver)
            self.context.nameImg.append(img_name)
            print("Se escribe correctamente el correo: " + correo)
        except NoSuchElementException:
            print("No se encontró el campo de correo.")

    def ingresaClave(self, datos):
        try:
            password = self.get_data()[int(datos)-1][excelObjects.columnPassword]
            txtPass1 = self.context.driver.find_element(*self.locator_password)
            txtPass1.send_keys(password)
            generateWord.send_text("Se ingresa Clave")
            img_name = generateWord.add_image_to_word(self.context.driver)
            self.context.nameImg.append(img_name)
        except NoSuchElementException:
            print("No se encontró el campo de contraseña.")

    def verificarLogueo(self):
        try:
            label = WebDriverWait(self.context.driver, 10).until(
                EC.presence_of_element_located(self.locator_verificacion)
            )
            textoOutput = label.text
            textoEsperado = "My Account"
            assert textoOutput == textoEsperado
            generateWord.send_text("Se logueo correctamente!")
            img_name = generateWord.add_image_to_word(self.context.driver)
            self.context.nameImg.append(img_name)
        except AssertionError:
            print("La verificación falló: el texto obtenido no coincide con el texto esperado.")
            generateWord.send_text("NO se logueo correctamente!")
            img_name = generateWord.add_image_to_word(self.context.driver)
            self.context.nameImg.append(img_name)
            raise
        except (NoSuchElementException, TimeoutException):
            print("No se encontró el elemento necesario para verificar el logueo.")
            generateWord.send_text("NO se logueo correctamente!")
            img_name = generateWord.add_image_to_word(self.context.driver)
            self.context.nameImg.append(img_name)
            raise AssertionError("La verificación falló: el texto obtenido no coincide con el texto esperado.")
        except Exception as e:
            print(f"Ocurrió un error inesperado: {str(e)}")

    def ingresar_sistema_usr_pass(self, datos):
        self.ingresaEmail(datos)
        self.ingresaClave(datos)
        self.click_Login()

