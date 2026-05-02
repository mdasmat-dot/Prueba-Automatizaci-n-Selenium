Feature: Demo Web Aplicacion OpenCart

  @Demo @Registro @xc-Data @pg-Registro
  Scenario Outline: Registro Exitoso
    Given Usuario ingresa a la web de OpenCart2 "<datos>"
    When Usuario da click en la opción Registro
    And Usuario llena los datos de Registro con2 "<datos>"
    And Usuario ingresa sus claves "<datos>"
    Then Se verifica el registro correcto

    Examples:
      | datos |
      |     1 |


  @Login @Demo @xc-Data @pg-Login
  Scenario Outline: Login Exitoso
    Given Usuario ingresa a la web de OpenCart2 "<datos>"
    When Usuario da click en la opcion Login
    And Usuario ingesa su correo "<datos>"
    And Usuario ingresa su contraseña "<datos>"
    Then Se verifica el Login correcto

    Examples:
      | datos |
      |     1 |

