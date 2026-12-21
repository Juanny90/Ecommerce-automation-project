Feature: Inicio de sesión

  Como cliente registrado
  quiero iniciar sesión
  para acceder a mi cuenta

  Scenario: Inicio de sesión exitoso
    Given existe una cuenta de prueba configurada
    And el usuario se encuentra en la página de login
    When ingresa un usuario válido
    And ingresa una contraseña válida
    And presiona el botón de login
    Then debería acceder correctamente a su cuenta

  Scenario: Inicio de sesión con credenciales incorrectas
    Given el usuario se encuentra en la página de login
    When ingresa credenciales incorrectas
    And presiona el botón de login
    Then debería visualizar un mensaje de error