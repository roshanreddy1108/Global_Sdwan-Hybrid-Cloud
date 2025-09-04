resource "azurerm_virtual_network" "main" {
  name                = "azure-vnet"
  address_space       = ["10.10.0.0/16"]
  location            = "East US"
  resource_group_name = "rg-network"
}