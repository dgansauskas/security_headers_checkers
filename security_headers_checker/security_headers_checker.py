from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import chromedriver_autoinstaller
import pandas as pd
from datetime import datetime


# Instalação do ChromeDriver
chromedriver_autoinstaller.install()

# Site fonte para consultas
security_website = "https://securityheaders.com/"

# timestamp do processo
process_date = datetime.now().strftime("%Y%m%d")

# csv file_name
csv_file_name = f"output/security_headers_report_{process_date}.csv"

# Input excel file
urls_excel_file = 'input/urls.xlsx' 
sheet_name = 'URL'


def check_security_headers(urls):
    '''
    Função utilizada para fazer consultas dos cabeçalhos de segurança de uma lista de URLs.
    :param urls: Lista de URLs para verificar os cabeçalhos de segurança.
    :return: Lista de resultados contendo os URLs e seus respectivos cabeçalhos de segurança.
    '''

    # Configurações para o modo headless
    chrome_options = Options()
    chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/85.0.4183.83 Safari/537.36")
    chrome_options.add_argument("--headless")  # Executa o navegador em modo headless
    chrome_options.add_argument("--disable-gpu")  # Necessário no Windows para o modo headless
    chrome_options.add_argument("--no-sandbox")  # Necessário para algumas distribuições Linux
    chrome_options.add_argument("--disable-dev-shm-usage")  # Para evitar problemas de memória compartilhada

    # Inicializa o navegador Chrome em modo headless
    driver = webdriver.Chrome(options=chrome_options)
    driver.get(security_website)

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
            possible_classes = ["score_red", "score_yellow", "score_green", "score_orange"]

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
                                header_results.append(f"{header_name}: GREEN")
                            elif "pill-red" in header.get_attribute("class"):
                                header_results.append(f"{header_name}: RED")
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

        # Atualiza o cache da página para a próxima iteração
        driver.refresh()

    driver.quit()
    return results

def run():
    '''
    Função principal para executar o script.
    '''

    print('-'*100)
    start_time = datetime.now()
    print("Iniciando o processo")

    # Ler input do arquivo excel
    df_urls = pd.read_excel(urls_excel_file, sheet_name=sheet_name)

    # Transformar coluna em lista
    urls = df_urls['URL'].tolist()

    # Verificar os cabeçalhos de segurança para a lista de URLs
    results = check_security_headers(urls)

    # Salvar resultados em um df
    df_results = pd.DataFrame(results)

    # Salvar o df em um arquivo CSV
    df_results.to_csv(csv_file_name, index=False)

    end_time = datetime.now() - start_time

    print('\n'+'-'*100)
    print(f"Relatório finalizado! Tempo de execução: {end_time}")

# ---------------------------------------------------------------
if __name__ == "__main__":

    run()