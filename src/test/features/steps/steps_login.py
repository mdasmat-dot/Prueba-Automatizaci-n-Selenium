from behave import *
from test.pages.LoginPage import demoLogin
from src.test.pages.pageDemoRegistro import demoRegistro

@when('Usuario da click en la opcion Login')
def step_impl(context):
    if context.ejecutar=="SI":
        context.pageRegistro = demoRegistro(context)
        context.pageRegistro.click_MyAccount()
        context.pageRegistro.click_Register()
      

@when('Usuario ingesa su correo "{datos}"')
def step_impl(context, datos):

    if context.ejecutar=="SI":
        context.pageLogin = demoLogin(context)
        context.pageLogin.ingresaEmail(datos)
    


@when('Usuario ingresa su contraseña "{datos}"')
def step_impl(context,datos):

    if context.ejecutar=="SI":
        context.pageLogin = demoLogin(context)
        context.pageLogin.ingresaClave(datos)
    


@then('Se verifica el Login correcto')
def step_impl(context):

    if context.ejecutar=="SI":
        context.pageLogin = demoLogin(context)
        context.pageLogin.click_Login()
        context.pageLogin.verificarLogueo()
    else:
        context.state = "NO-EXECUTED"