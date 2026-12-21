Feature: Checkout

  Como cliente
  quiero completar el proceso de checkout
  para finalizar mi compra

  Scenario: Acceder al checkout con un producto
    Given el usuario tiene el producto "Skinsheen Bronzer Stick" en el carrito
    When inicia el checkout como invitado
    Then debería visualizar el formulario de checkout

  Scenario: Completar los datos obligatorios
    Given el usuario tiene el producto "Skinsheen Bronzer Stick" en el carrito
    And inició el checkout como invitado
    When completa los datos obligatorios
    Then debería poder confirmar la compra