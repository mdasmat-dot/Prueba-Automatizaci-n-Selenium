Feature: Vamos a probar la visualización de los formularios


Scenario Outline: 
    Given El ususario ingresa al sistema "<datos>"
    When El usuario Ingresa al Dashboard selecciona Reportes
    And El usuario Ingresa al Dashboard y selecciona Reporte de Mantenimiento


    Examples:
      | datos |
      |     1 |
