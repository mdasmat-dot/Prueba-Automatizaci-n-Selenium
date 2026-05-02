from behave import *
from test.pages.LoginPage import LoginPage, demoLogin
from src.test.pages.pageDemoRegistro import demoRegistro


@Given('El ususario ingresa al sistema "{datos}"') # type: ignore
def step_impl(context, datos):
    login =  LoginPage()
    login.ingresar_sistema_usr_pass(datos)

    
@When ('El usuario Ingresa al Dashboard y selecciona Reporte de Mantenimiento')
def step_impl(context):
     dashboard_page = DashboarPage()
     dashboard_page.ingresar_seccion_reporteMantenimiento()

  