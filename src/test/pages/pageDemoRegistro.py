from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import TimeoutException
from src.test.library.excel_reader import data
import src.test.pages.Objects.excelObjects as excelObjects
import src.test.library.word_generate as generateWord
class demoRegistro:

    def __init__(self, context):
        self.context = context
    
    def get_data(self):
        return data(self.context.excel,self.context.hoja)
    
    def lecturaexcel(self, datos):
        ejecucion = self.get_data()[int(datos)-1][excelObjects.columnEjecucion]
        self.context.nameEscenario = f"{self.get_data()[int(datos)-1][excelObjects.columnEscenario]}-{datos}"
        return ejecucion

    def inicializarWord(self, datos):
        
        if self.get_data()[int(datos)-1][excelObjects.columnCP]:
            self.context.CasoPrueba=self.get_data()[int(datos)-1][excelObjects.columnCP]
            print(f"[LOG] {self.context.CasoPrueba}")
        self.context.Precondiciones =    self.get_data()[int(datos)-1][excelObjects.columnPrecondiciones]
        self.context.ResultadoEsperado = self.get_data()[int(datos)-1][excelObjects.columnResultadoEsperado]
        print(f"[LOG]{self.context.ResultadoEsperado} ")
        generateWord.crear_tabla_inicio(self.context.nameEscenario,self.context.Precondiciones,self.context.ResultadoEsperado,self.context)
  
    def abrir_URL(self, datos):
        URL = self.get_data()[int(datos)-1][excelObjects.columnURL]
        self.context.driver.get(URL)
        self.context.driver.implicitly_wait(10)
        self.context.driver.maximize_window()
        generateWord.send_text("Se ingresa a la URL")
        img_name = generateWord.add_image_to_word(self.context.driver)
        self.context.nameImg.append(img_name)
        print("Se abre correctamente la URL: "+URL)

    def ingresaNombre(self, datos):
        try:
            
            nombre = self.get_data()[int(datos)-1][excelObjects.columnNombre]
            txtFirstName = self.context.driver.find_element(By.ID, "input-firstname")
            txtFirstName.send_keys(nombre)
            print("Se escribe correctamente el nombre: "+nombre)
        except NoSuchElementException:
            print("No se encontró el elemento necesario para realizar la verificación.")


    def ingresaApellido(self, datos):
        try:
            apellido = self.get_data()[int(datos)-1][excelObjects.columnApellido]
            txtLastname = self.context.driver.find_element(By.ID, "input-lastname")
            txtLastname.send_keys(apellido)
            print("Se escribe correctamente el apellido: "+apellido)
        except NoSuchElementException:
            print("No se encontró el elemento necesario para realizar la verificación.")

    
    def ingresaEmail(self, datos):
        try:
            correo = self.get_data()[int(datos)-1][excelObjects.columnCorreo]
            txtEmail = self.context.driver.find_element(By.ID, "input-email")
            txtEmail.send_keys(correo)
            print("Se escribe correctamente el correo: "+correo)
        except NoSuchElementException:
            print("No se encontró el elemento necesario para realizar la verificación.")

    
    def ingresaTelefono(self, datos):
        try:
            telefono = self.get_data()[int(datos)-1][excelObjects.columnTelefono]
            txtPhone = self.context.driver.find_element(By.ID, "input-telephone")
            txtPhone.send_keys(telefono)
            generateWord.send_text("Se ingresa los datos")
            img_name = generateWord.add_image_to_word(self.context.driver)
            self.context.nameImg.append(img_name)
            print("Se escribe correctamente el telefono: "+telefono)
        except NoSuchElementException:
            print("No se encontró el elemento necesario para realizar la verificación.")


    def click_MyAccount(self):
        try:
            btn_my_account = self.context.driver.find_element(By.LINK_TEXT, "My Account")
            btn_my_account.click()
            generateWord.send_text("Se de click a MyAccount")
            img_name = generateWord.add_image_to_word(self.context.driver)
            self.context.nameImg.append(img_name)
            print("Se da click a MyAccount ")
        except NoSuchElementException:
            print("No se encontró el elemento necesario para realizar la verificación.")


    def click_Register(self):
        try:
            listLogin = self.context.driver.find_element(By.LINK_TEXT, "Login")
            listLogin.click()
            generateWord.send_text("Se de click a Register")
            img_name = generateWord.add_image_to_word(self.context.driver)
            self.context.nameImg.append(img_name)
            print("Se da click a Register ")
        except NoSuchElementException:
            print("No se encontró el elemento necesario para realizar la verificación.")


    def click_Continue(self):
        try:
            btnContinue = self.context.driver.find_element(By.LINK_TEXT, "Continue")
            btnContinue.click()
            generateWord.send_text("Se de click a Continue")
            img_name = generateWord.add_image_to_word(self.context.driver)
            self.context.nameImg.append(img_name)
            print("Se da click a Continue ")
        except NoSuchElementException:
            print("No se encontró el elemento necesario para realizar la verificación.")

    def ingresaClave(self, datos):
        try:
            password = self.get_data()[int(datos)-1][excelObjects.columnPassword]            
            txtPass1 = self.context.driver.find_element(By.ID, "input-password")
            txtPass1.send_keys(password)  
            generateWord.send_text("Se ingresa Clave")
            img_name = generateWord.add_image_to_word(self.context.driver)
            self.context.nameImg.append(img_name)
        except NoSuchElementException:
            print("No se encontró el elemento necesario para realizar la verificación.")

    def ingresaConfirmación(self, datos):
        try:            
            password = self.get_data()[int(datos)-1][excelObjects.columnPassword]    
            txtPass2 = self.context.driver.find_element(By.ID, "input-confirm")
            txtPass2.send_keys(password)
            generateWord.send_text("Se ingresa Confirmacion Clave")
            img_name = generateWord.add_image_to_word(self.context.driver)
            self.context.nameImg.append(img_name)

        except NoSuchElementException:
            print("No se encontró el elemento necesario para realizar la verificación.")

    def click_Privacidad(self):
        try:
            checkBox = self.context.driver.find_element(By.NAME, "agree")
            checkBox.click()
            generateWord.send_text("Se da click Privacidad")
            img_name = generateWord.add_image_to_word(self.context.driver)
            self.context.nameImg.append(img_name)
        except NoSuchElementException:
            print("No se encontró el elemento necesario para realizar la verificación.")

    def click_Continuar(self):
        try:
            btnSumit = self.context.driver.find_element(By.CSS_SELECTOR, "input[class='btn btn-primary']")
            btnSumit.click()
            generateWord.send_text("Se da click a Submit")
            img_name = generateWord.add_image_to_word(self.context.driver)
            self.context.nameImg.append(img_name)
        except NoSuchElementException:
            print("No se encontró el elemento necesario para realizar la verificación.")


    def verificarRegistro(self):
        try:
            label = WebDriverWait(self.context.driver, 10).until(EC.presence_of_element_located((By.XPATH, "//*[@id='content']/p[1]")))
            textoOutput = label.text
            textoEsperado = "Congratulations! Your new account has been successfully created!"
            assert textoOutput == textoEsperado
            generateWord.send_text("Se verifica el registro")
            img_name = generateWord.add_image_to_word(self.context.driver)
            self.context.nameImg.append(img_name)
        except AssertionError:
            print("La verificación falló: el texto obtenido no coincide con el texto esperado.")
            generateWord.send_text("NO se registró correctamente!")
            img_name = generateWord.add_image_to_word(self.context.driver)
            self.context.nameImg.append(img_name)
            raise AssertionError("La verificación falló: el texto obtenido no coincide con el texto esperado.")   
        except NoSuchElementException:
            print("No se encontró el elemento necesario para realizar la verificación.")
            generateWord.send_text("NO se registró correctamente!")
            img_name = generateWord.add_image_to_word(self.context.driver)
            self.context.nameImg.append(img_name)
            raise AssertionError("La verificación falló: el texto obtenido no coincide con el texto esperado.")
        except TimeoutException:
            print("No se encontró el elemento necesario para realizar la verificación.")
            generateWord.send_text("NO se registró correctamente!")
            img_name = generateWord.add_image_to_word(self.context.driver)
            self.context.nameImg.append(img_name)
            raise AssertionError("La verificación falló: el texto obtenido no coincide con el texto esperado.")
        except Exception as e:
            print(f"Ocurrió un error inesperado: {str(e)}")
            generateWord.send_text(f"Ocurrió un error inesperado: {str(e)}")
            img_name = generateWord.add_image_to_word(self.context.driver)
            self.context.nameImg.append(img_name)
            raise AssertionError(f"Ocurrió un error inesperado: {str(e)}")
