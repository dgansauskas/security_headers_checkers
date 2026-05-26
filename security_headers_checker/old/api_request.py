# import requests
# from bs4 import BeautifulSoup
 
# def check_security_headers(urls):
#     results = {}
#     for url in urls:
#         full_url = f"https://securityheaders.com/?q={url}&followRedirects=on"
#         response = requests.get(full_url)
#         soup = BeautifulSoup(response.content, 'html.parser')
#         print(soup)
#         score_div = soup.find('div', class_='score')
#         if score_div:
#             grade = score_div.text.strip()
#         else:
#             grade = "No score found"
#         results[url] = grade
#     return results
 
# # Lista de URLs para verificar
# urls = [
#     "alertmanager-stflabs.apps.stefanini.io",
#     "prometheus-stflabs.apps.stefanini.io",
#     "backend-translator-api.apps.stefanini.io",
#     "backend-translator",
#     "mentoring.stefanini.io",
#     "mentoringv1-web.apps.stefanini.io",
#     "babel.stefanini.io",
#     "babel-api.apps.stefanini.io",
#     "backend-tasks-api.apps.stefanini.io",
#     "mentoring-api.belgo.com.br",
#     "mentoring-oauth.belgo.com.br",
#     "mentoring.belgo.com.br",
#     "cipa.faas.stefanini.io",
#     "comissao-api.apps.stefanini.io",
#     "gestao-comissao-web.apps.stefanini.io",
#     "corporativo-api.apps.stefanini.io",
#     "ads-stflabs-corporativo-frontend-web.apps.stefanini.io",
#     "pesquisacandidato-api.apps.stefanini.io",
#     "pesquisacandidato-web.apps.stefanini.io",
#     "easyhunting-api.apps.stefanini.io",
#     "easyhunting.stefanini.io",
#     "gestao-estoque-api.apps.stefanini.io",
#     "gestao-estoque-web.apps.stefanini.io",
#     "idigital.apps.stefanini.io",
#     "mapadecarreiras-api.apps.stefanini.io",
#     "mapadecarreiras-web.apps.stefanini.io",
#     "mentoring-web.apps.stefanini.io",
#     "mentorize-mentoring-api.apps.stefanini.io",
#     "belgo-mentoring-api.apps.stefanini.io",
#     "sebrae-mentoring-api.apps.stefanini.io",
#     "stefanini-mentoring-api.apps.stefanini.io",
#     "mentoria.sebrae.com.br",
#     "mentorize.alelo.com.br",
#     "curriculum-api.apps.stefanini.io",
#     "extractcv-api.apps.stefanini.io",
#     "modulocv-web.apps.stefanini.io",
#     "painelgp.apps.stefanini.io",
#     "pocket-api.apps.stefanini.io",
#     "pocket.stefanini.io",
#     "pulse-api.apps.stefanini.io",
#     "pulse.apps.stefanini.io",
#     "rabbit-labs.stefanini.io",
#     "share-api.apps.stefanini.io",
#     "share.stefanini.io",
#     "skillmapping-api.apps.stefanini.io",
#     "skillmapping-web.apps.stefanini.io",
#     "topaz-commission-api.apps.stefanini.io",
#     "comissaotopaz-web.apps.stefanini.io",
#     "virtualassistant2-api.apps.stefanini.io",
#     "vitrine.stefanini.io",
#     "vt.apps.stefanini.io",
#     "api-webservice.stefanini.io",
#     "workplacev2-api.apps.stefanini.io",
#     "rotina-api.apps.stefanini.io",
#     "workplacev2.stefanini.io",
#     "workplace.apps.stefanini.io"
# ]
 
# # Verificar os cabeçalhos de segurança para a lista de URLs
# results = check_security_headers(urls)
 
# # Imprimir os resultados
# for url, grade in results.items():
#     print(f"{url}: {grade}")






# import requests
# from bs4 import BeautifulSoup
# import pandas as pd

# def check_security_headers(urls):
#     results = []
#     for url in urls:
#         full_url = f"https://api.securityheaders.com/?q=scotthelme.co.uk&hide=on&followRedirects=onx-api-key:{url}"
#         # full_url = f"https://securityheaders.com/?q={url}&followRedirects=on"
#         response = requests.get(full_url)
#         print(response.content)
#         soup = BeautifulSoup(response.content, 'html.parser')
#         score_div = soup.find('div', class_='score')
#         if score_div:
#             grade = score_div.text.strip()
#         else:
#             grade = "No score found"
#         results.append({'URL': url, 'Grade': grade})
#     return results

# # Lista de URLs para verificar
# urls = [
#     "alertmanager-stflabs.apps.stefanini.io",
#     "prometheus-stflabs.apps.stefanini.io",
#     "backend-translator-api.apps.stefanini.io",
#     "backend-translator",
#     "mentoring.stefanini.io",
#     "mentoringv1-web.apps.stefanini.io",
#     "babel.stefanini.io",
#     "babel-api.apps.stefanini.io",
#     "backend-tasks-api.apps.stefanini.io",
#     "mentoring-api.belgo.com.br",
#     "mentoring-oauth.belgo.com.br",
#     "mentoring.belgo.com.br",
#     "cipa.faas.stefanini.io",
#     "comissao-api.apps.stefanini.io",
#     "gestao-comissao-web.apps.stefanini.io",
#     "corporativo-api.apps.stefanini.io",
#     "ads-stflabs-corporativo-frontend-web.apps.stefanini.io",
#     "pesquisacandidato-api.apps.stefanini.io",
#     "pesquisacandidato-web.apps.stefanini.io",
#     "easyhunting-api.apps.stefanini.io",
#     "easyhunting.stefanini.io",
#     "gestao-estoque-api.apps.stefanini.io",
#     "gestao-estoque-web.apps.stefanini.io",
#     "idigital.apps.stefanini.io",
#     "mapadecarreiras-api.apps.stefanini.io",
#     "mapadecarreiras-web.apps.stefanini.io",
#     "mentoring-web.apps.stefanini.io",
#     "mentorize-mentoring-api.apps.stefanini.io",
#     "belgo-mentoring-api.apps.stefanini.io",
#     "sebrae-mentoring-api.apps.stefanini.io",
#     "stefanini-mentoring-api.apps.stefanini.io",
#     "mentoria.sebrae.com.br",
#     "mentorize.alelo.com.br",
#     "curriculum-api.apps.stefanini.io",
#     "extractcv-api.apps.stefanini.io",
#     "modulocv-web.apps.stefanini.io",
#     "painelgp.apps.stefanini.io",
#     "pocket-api.apps.stefanini.io",
#     "pocket.stefanini.io",
#     "pulse-api.apps.stefanini.io",
#     "pulse.apps.stefanini.io",
#     "rabbit-labs.stefanini.io",
#     "share-api.apps.stefanini.io",
#     "share.stefanini.io",
#     "skillmapping-api.apps.stefanini.io",
#     "skillmapping-web.apps.stefanini.io",
#     "topaz-commission-api.apps.stefanini.io",
#     "comissaotopaz-web.apps.stefanini.io",
#     "virtualassistant2-api.apps.stefanini.io",
#     "vitrine.stefanini.io",
#     "vt.apps.stefanini.io",
#     "api-webservice.stefanini.io",
#     "workplacev2-api.apps.stefanini.io",
#     "rotina-api.apps.stefanini.io",
#     "workplacev2.stefanini.io",
#     "workplace.apps.stefanini.io"
# ]

# # Verificar os cabeçalhos de segurança para a lista de URLs
# results = check_security_headers(urls)

# # Criar um DataFrame a partir dos resultados
# df = pd.DataFrame(results)

# # Salvar o DataFrame em um arquivo CSV
# df.to_csv('security_headers_results.csv', index=False)

# # Imprimir os resultados
# print(df)

import requests
import pandas as pd

def check_security_headers(urls):
    results = []
    for url in urls:
        full_url = f"https://http-observatory.security.mozilla.org/api/v1/analyze?host={url}&hidden=true&rescan=true"
        response = requests.get(full_url)
        print(f'\nurl:{url}\nstatus_code: {response.status_code}: {response.reason}\n\nresponse_json:\n{response.json()}\n\nresponse_headers:\n{response.headers}\n\nresponse_request_headers:\n{response.request.headers}')
        print('-'*100)
        
        # Verifique se a resposta é bem-sucedida
        if response.status_code != 200:
            print(f"Failed to retrieve data for {url}, status code: {response.status_code}")
            results.append({'URL': url, 'Grade': "Failed to retrieve", 'Likelihood Indicator': None})
            continue
        
        data = response.json()
        
        # Verifica se as chaves 'grade' e 'likelihood_indicator' estão presentes
        grade = data.get('grade', 'No grade found')
        likelihood_indicator = data.get('likelihood_indicator', 'No indicator found')
        
        results.append({'URL': url, 'Grade': grade, 'Likelihood Indicator': likelihood_indicator})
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
# print(df)