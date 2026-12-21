Feature: Carrito de compras

  Como cliente de la tienda
  quiero administrar los productos de mi carrito
  para poder realizar una compra

  Scenario: Agregar un producto al carrito
    Given el usuario se encuentra en la página principal
    When selecciona el producto "Skinsheen Bronzer Stick"
    And agrega el producto al carrito
    Then el producto "Skinsheen Bronzer Stick" debería aparecer en el carrito

  Scenario: Modificar la cantidad de un producto
    Given el usuario tiene el producto "Skinsheen Bronzer Stick" en el carrito
    When modifica la cantidad del producto a "2"
    Then la cantidad del producto debería ser "2"

  Scenario: Eliminar un producto del carrito
    Given el usuario tiene el producto "Skinsheen Bronzer Stick" en el carrito
    When elimina el producto del carrito
    Then el carrito debería estar vacío

  Scenario: Agregar dos productos distintos
    Given el usuario tiene el producto "Skinsheen Bronzer Stick" en el carrito
    And el usuario se encuentra en la página principal
    When selecciona el producto "Absolue Eye Precious Cells"
    And agrega el producto al carrito
    Then el producto "Skinsheen Bronzer Stick" debería aparecer en el carrito
    And el producto "Absolue Eye Precious Cells" debería aparecer en el carrito
