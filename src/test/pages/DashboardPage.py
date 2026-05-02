import src.test.library.word_generate as generateWord
import src.test.pages.Objects.excelObjects as excelObjects
from src.test.library.excel_reader import data
from test.pages import BasePage

import src.test.library.util_web
class DashboarPage(BasePage):
        
    def __init__(self):
        super().__init__()  
        """ 
            ver si tienen Base page o decorador para los metodos del webdriver
            aca instancio la clase y agrego los localizadores propios de la page
        """
        self.reportesXpath = 'XpathDe Reportes'
        self.reporteMantenimientoXpath = 'Xpath de reporte de mantenimiento'
        self.inputtextTitulo = 'Xpath de reporte de mantenimiento'
    
    def ingresar_seccion_reporteMantenimiento(self):
        """deberían estar encapsulados los métodos de accion con el webdriver
        en este caso utilizaré una Base Page donde se encuentran
        """
        #ingresamos a la seccion de reportes
        self.click_element(self.reportesXpath)
        #ingresamos a la seccion de reportes
        self.click_element(self.reportesXpath)

        print(self.get_text(self.inputtextTitulo))













