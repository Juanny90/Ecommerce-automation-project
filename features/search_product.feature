Feature: Búsqueda de productos

  Como cliente de la tienda
  quiero buscar productos
  para encontrar rápidamente lo que deseo comprar

  Scenario: Buscar un producto existente
    Given el usuario se encuentra en la página principal
    When busca el producto "Skinsheen Bronzer Stick"
    Then debería visualizar el producto "Skinsheen Bronzer Stick"

  Scenario: Buscar un producto inexistente
    Given el usuario se encuentra en la página principal
    When busca el producto "ProductoQueNoExiste123"
    Then debería visualizar un mensaje indicando que no hay resultados