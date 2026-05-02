from behave import *
from src.test.pages.pageDemoRegistro import demoRegistro
from src.test.library.util_web import *

@given('Usuario ingresa a la web de OpenCart2 "{datos}"')
def step_impl(context, datos):
    context.excel=get_tag_value(context.tags,"xc-")+".xlsx"
    context.hoja=get_tag_value(context.tags,"pg-")
    context.pageRegistro = demoRegistro(context)
    context.ejecutar = context.pageRegistro.lecturaexcel(datos)
    if context.ejecutar=="SI":
        context.state = None
        context.pageRegistro.inicializarWord(datos)
        context.pageRegistro.abrir_URL(datos)


@when('Usuario da click en la opción Registro')
def step_impl(context):
    if context.ejecutar=="SI":
        context.pageRegistro = demoRegistro(context)
        context.pageRegistro.click_MyAccount()
        context.pageRegistro.click_Register()
        context.pageRegistro.click_Continue()

@when('Usuario llena los datos de Registro con2 "{datos}"')
def step_impl(context, datos):
    if context.ejecutar=="SI":
        context.pageRegistro = demoRegistro(context)
        context.pageRegistro.ingresaNombre(datos)
        context.pageRegistro.ingresaApellido(datos)
        context.pageRegistro.ingresaEmail(datos)
        context.pageRegistro.ingresaTelefono(datos)

@when('Usuario ingresa sus claves "{datos}"')
def step_impl(context,datos):
    if context.ejecutar=="SI":
        context.pageRegistro = demoRegistro(context)
        context.pageRegistro.ingresaClave(datos)
        context.pageRegistro.ingresaConfirmación(datos)
        context.pageRegistro.click_Privacidad()

@then('Se verifica el registro correcto')
def step_impl(context):
    if context.ejecutar=="SI":
        context.pageRegistro = demoRegistro(context)
        context.pageRegistro.click_Continuar()
        context.pageRegistro.verificarRegistro()
        
    else:
        context.state = "NO-EXECUTED"



