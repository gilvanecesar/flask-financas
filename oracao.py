from selenium import webdriver
import time

# Cria uma instância do Firefox
driver = webdriver.Firefox()

# Abre o site
driver.get("http://querofretes.com.br")

# Mantém o navegador aberto por 10 segundos
time.sleep(10)

# Fecha o navegador
driver.quit()
