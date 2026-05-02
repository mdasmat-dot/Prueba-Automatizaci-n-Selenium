import os
import configparser
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service as ServiceChrome
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.service import Service as ServiceEdge
from selenium import webdriver
from selenium.webdriver import EdgeOptions
from behave import *
from datetime import datetime
import src.test.library.word_generate as generateWord
from src.test.library.utils import *
from src.test.library.variables import *
from src.test.library.storage_connection import *
from src.test.library.db_connection import *

def before_all(context):
    context.newNames = []
    context.hostname=os.environ.get('COMPUTERNAME','')
    context.step_img = []
    
    # Configuración de la conexión a la base de datos
    config = configparser.ConfigParser()
    config.read('browser.properties')
    context.log = config.get('General', 'log')
    context.proyecto= config.get('General','proyecto')
    log = context.log
    if log.lower()=='true':
        context.table_client = get_table_client()

def after_all(context):
    if not hasattr(context, 'evidence_path'):
        modify_json_behave(context.step_img, json_behave_path, json_new_path,context.newNames)
        
        # Generate the HTML report
        data_json_path= os.path.join(os.getcwd(), "New.pretty.output")
        data = process_data_json(data_json_path)
        total_scenarios, total_steps, scenarios_information= count_total_scenarios_and_steps(data)
        report_folder = create_report_folder(template_folder_path, report_folder_path, source_files, source_directories, source_dir_path, word_path1)
        
        delete_screenshots_folder(source_directories)
        
        generate_html_for_all_features(html_features_template, report_folder, data, total_scenarios, total_steps, scenarios_information)
        generate_html_for_each_feature(html_for_each_feature_template, report_folder, data)
        json_to_junit('json.pretty.output', 'output.xml')
        
        # Borrar la carpeta de evidencias
        if os.path.exists(word_path1):
            shutil.rmtree(word_path1)
            print(f"La carpeta '{word_path1}' ha sido borrada.")
        else:
            print(f"La carpeta '{word_path1}' no existe.")


@fixture
def navegador(context):
    config = configparser.ConfigParser()
    config.read('browser.properties')
    browser = config.get('General', 'browser')
    version = config.get('General','version')
    headless = config.get('General','headless')
        
    ruta_proyecto = os.getcwd()+"/src/test/resources/drivers/"+browser+"/"
    if browser.lower() == "chrome":
        ruta_proyecto = ruta_proyecto+version+"/chromedriver.exe"
        chrome_options = Options()
        chrome_options.add_argument("--ignore-certificate-errors")

        if headless.lower()=='true':
            chrome_options.add_argument("--headless")
        chrome_service = ServiceChrome(ruta_proyecto)
        context.driver = webdriver.Chrome(service=chrome_service, options=chrome_options)

    elif browser.lower() == "firefox":
        ruta_proyecto = ruta_proyecto+version+"/geckodriver.exe"
        firefox_options = FirefoxOptions()
        firefox_options.add_argument("--ignore-certificate-errors")

        if headless.lower()=='true':
            firefox_options.add_argument("--headless")
        firefox_service = Service(ruta_proyecto)
        context.driver = webdriver.Firefox(service=firefox_service, options=firefox_options)

    elif browser.lower() == "edge":
        ruta_proyecto = ruta_proyecto+version+"/msedgedriver.exe"
        edge_options = EdgeOptions()
        edge_options.add_argument("--ignore-certificate-errors")

        if headless.lower()=='true':
            edge_options.add_argument("--headless")
        edge_options.use_chromium = True 
        edge_service = ServiceEdge(ruta_proyecto)
        context.driver = webdriver.Edge(service=edge_service, options=edge_options)

    else:
        raise ValueError("Unsupported browser!")
    yield context.driver


def before_scenario(context, scenario):
    print("Inicializando el navegador...")
    use_fixture(navegador, context)
    context.start_time=datetime.now()
    generateWord.start_up_word(scenario.name)
    context.name_scenario = scenario.name

    #Inicializacion conexion a BD
    config = configparser.ConfigParser()
    config.read('database.properties')
    context.flagBD = config.get('Database', 'Ejecutar')
    
    if context.flagBD.lower() =='true':
        context.conexionBD = connectionBD()

    

def after_scenario(context, scenario):
    context.driver.quit()
    #Cerrar conexion a BD
    if context.flagBD.lower() =='true':
        context.conexionBD.close()
        print("[LOG] Se cierra la conexion a la BD")

    if context.state is not None:
        generateWord.borrar_word()
        scenario.set_status("skipped")

        scenario_NewName = {
            'scenario_name': scenario.name,
            'scenario_new_name': "Escenario Skipeado"
        }
        context.newNames.append(scenario_NewName)

    else:
        if hasattr(context, 'nameEscenario'):
            scenario_NewName = {
                'scenario_name': scenario.name,
                'scenario_new_name': context.nameEscenario
            }
            context.newNames.append(scenario_NewName)

        generateWord.end_to_word(scenario.status.name,context)
        
        # Guardar los resultados del escenario en la base de datos
        log = context.log
        if log.lower()=='true':
            try:
                context.end_time = datetime.now()
                context.timer = context.end_time - context.start_time
                context.estado = str(scenario.status).split('.')[-1].capitalize()
                context.framework = "Web"
                save_to_table(context, scenario)
            except Exception as e:
                print(f"Error al guardar datos del escenario en la base de datos: {e}")

def before_step(context, step):
    context.nameImg=[]

def after_step(context, step):
    print(context.state)
    if context.state is None:
        if hasattr(context,"nameImg"):
            step_img={
                'scenario_name': context.name_scenario,
                'step_name': step.name,
                'imagen': context.nameImg
            }
            context.step_img.append(step_img)
    else:
        step_img={
                'scenario_name': context.name_scenario,
                'step_name': step.name,
                'imagen': context.nameImg
            }
        context.step_img.append(step_img)