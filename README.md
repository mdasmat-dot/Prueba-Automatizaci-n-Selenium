## Para ejecutar los sctripts mediante los features:
`behave --tags=Prueba1 --no-skipped`

## Generar un archivo de requisitos que incluya todas las dependencias instaladas en tu entorno actual:
`pip freeze > requirements.txt`

## Para instalar todos los Prerequisitos:
`pip install -r requirements.txt` 

## Consideraciones de Mobile
Usar la versión de appium v.2.5.2
`npm install -g appium`
Instalar uautomator2:
`npm update -g appium appium-uiautomator2-driver`
Usar appium Inspector v.2024.3.4