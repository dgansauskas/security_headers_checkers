from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import chromedriver_autoinstaller
import pandas as pd

# Instalação do ChromeDriver
chromedriver_autoinstaller.install()

def check_security_headers(urls):

    # Configurações para o modo headless
    chrome_options = Options()
    chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/85.0.4183.83 Safari/537.36")
    chrome_options.add_argument("--headless")  # Executa o navegador em modo headless
    chrome_options.add_argument("--disable-gpu")  # Necessário no Windows para o modo headless
    chrome_options.add_argument("--no-sandbox")  # Necessário para algumas distribuições Linux
    chrome_options.add_argument("--disable-dev-shm-usage")  # Para evitar problemas de memória compartilhada

    # Inicializa o navegador Chrome em modo headless
    driver = webdriver.Chrome(options=chrome_options)
    driver.get("https://securityheaders.com/")

    results = []
    for url in urls:
        try:
            # Localiza o campo de entrada e insere a URL
            input_element = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.ID, "q"))
            )
            input_element.clear()
            input_element.send_keys(url)
            input_element.send_keys(Keys.RETURN)

            # Aguarda que a seção do relatório seja carregada
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CLASS_NAME, "reportSection"))
            )

            # Variáveis para armazenar o score
            score = "Score não encontrado"
            possible_classes = ["score_red", "score_yellow", "score_green"]

            for class_name in possible_classes:
                try:
                    # Tenta encontrar o elemento com a classe de score
                    score_element = driver.find_element(By.CLASS_NAME, class_name)
                    # Encontra o <span> e extrai o texto
                    score = score_element.find_element(By.TAG_NAME, "span").text
                    break  # Sai do loop se um elemento for encontrado
                except Exception:
                    continue  # Tenta a próxima classe se não encontrar

            # Extrair dados da tabela reportTable
            table = driver.find_element(By.CLASS_NAME, "reportTable")
            table_data = {}
            for row in table.find_elements(By.CLASS_NAME, "tableRow"):
                try:
                    label = row.find_element(By.CLASS_NAME, "tableLabel").text
                    if "Headers:" in label:
                        headers = row.find_elements(By.CLASS_NAME, "headerItem")
                        header_results = []
                        for header in headers:
                            header_name = header.text
                            if "pill-green" in header.get_attribute("class"):
                                header_results.append(f"{header_name}: Green")
                            elif "pill-red" in header.get_attribute("class"):
                                header_results.append(f"{header_name}: Red")
                        table_data["Headers"] = "; ".join(header_results)
                    else:
                        value = row.find_element(By.CLASS_NAME, "tableCell").text
                        table_data[label] = value
                except Exception:
                    continue  # Se não conseguir extrair algum dado, continue

            # Adiciona os dados extraídos aos resultados
            results.append({'URL': url, 'Score': score, **table_data})
            print(f"Checked {url}: Score={score}, Data={table_data}")

        except Exception as e:
            print(f"Failed to retrieve data for {url}: {e}")
            results.append({'URL': url, 'Score': "Failed to retrieve"})

        # Atualiza a página para a próxima iteração
        driver.refresh()

    driver.quit()
    return results

# Lista de URLs para verificar
urls = [
    "alertmanager-stflabs.apps.stefanini.io",
    "prometheus-stflabs.apps.stefanini.io",
    "google.com",
    "g1.globo.com",
    "linkedin.com"
    # ... outras URLs
]

# Verificar os cabeçalhos de segurança para a lista de URLs
results = check_security_headers(urls)

# Criar um DataFrame a partir dos resultados
df = pd.DataFrame(results)

# Salvar o DataFrame em um arquivo CSV
df.to_csv('security_headers_results.csv', index=False)

# Imprimir os resultados
print(df)