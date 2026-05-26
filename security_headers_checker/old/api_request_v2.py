import requests

# Lista de URLs para verificar
urls = [
    "agent-gruponos.stefanini.io",
    "aldomais.stefanini.io",
    "account.stefanini.io",
    "alertmanager.stefanini.io",
    "api-serpro-hom.stefanini.io",
    "api-twilio-labdigital.stefanini.io",
    "api-webservice.stefanini.io",
    "babel.stefanini.io",
    "banco-honda.stefanini.io",
    "client.vpn.stefanini.io",
    "cloud.stefanini.io",
    "cloud.zabbix.stefanini.io",
    "cloudsupport.stefanini.io",
    "cloudteam.stefanini.io",
    "coe-cloud.stefanini.io",
    "coe.stefanini.io",
    "crp-backend.stefanini.io",
    "crp-web.stefanini.io",
    "devops.stefanini.io",
    "dreamfactory.stefanini.io",
    "eletrozema.stefanini.io",
    "es-ob.stefanini.io",
    "filebrowser.stefanini.io",
    "finastra.stefanini.io",
    "git.stefanini.io",
    "goodyear.stefanini.io",
    "grafana.gerdau.zabbix.stefanini.io",
    "graylog.svx.stefanini.io",
    "hom.sistemascorporativos.otrs.stefanini.io",
    "idigital.apps.stefanini.io",
    "keycloak-rchlo.apps.stefanini.io",
    "kibana.banco-honda.stefanini.io",
    "kibana-prd.banco-honda.stefanini.io",
    "kubernetes.stefanini.io",
    "lab.stefanini.io",
    "labs.stefanini.io",
    "lb.aws.stefanini.io",
    "lb.stf.stefanini.io",
    "lb.stf.stefanini.io",
    "lunelli.apps.stefanini.io",
    "mapadecarreiras-api.apps.stefanini.io",
    "mapadecarreiras-web.apps.stefanini.io",
    "mentoring-api.belgo.com.br.stefanini.io",
    "mentoring.stefanini.io",
    "metrics.stefanini.io",
    "migracao.stefanini.io",
    "migracaoale.stefanini.io",
    "monitor-gruponos.stefanini.io",
    "monitoramento-gruponos.stefanini.io",
    "monitoramento.stefanini.io",
    "mozaiko.stefanini.io",
    "moziko.stefanini.io",
    "msp.stefanini.io",
    "necxt.stefanini.io",
    "nts.stefanini.io",
    "ob.stefanini.io",
    "observabilidade-gruponos.stefanini.io",
    "observabilidade.stefanini.io",
    "ops.stefanini.io",
    "pocket-api.apps.stefanini.io",
    "prometheus.stefanini.io",
    "proxy.cloud.zabbix.stefanini.io",
    "pulse-api.apps.stefanini.io",
    "pulse.apps.stefanini.io",
    "pyroscope-ops.apps.stefanini.io",
    "rchlo.apps.stefanini.io",
    "registry.stefanini.io",
    "reports-latam.stefanini.io",
    "reports-metabaselatam.stefanini.io",
    "reports-vitrine.stefanini.io",
    "sandbox.banco-honda.stefanini.io",
    "sandbox.stefanini.io",
    "sendmail-api.apps.stefanini.io",
    "sendmail.stefanini.io",
    "serpro.zammad.stefanini.io",
    "share-api.apps.stefanini.io",
    "share.stefanini.io",
    "shoptaurusbr.stefanini.io",
    "signo.stefanini.io",
    "sistemascorporativos.stefanini.io",
    "staging.zammad.stefanini.io",
    "stefanini-mentoring-api.apps.stefanini.io",
    "stefanini.io",
    "stfcorp.stefanini.io",
    "taiga.stefanini.io",
    "taurusexport.stefanini.io",
    "teamcloud.stefanini.io",
    "teampass.stefanini.io",
    "teste-api-zserpro-master.stefanini.io",
    "teste-banco-honda.stefanini.io",
    "teste-mentoring.stefanini.io",
    "tools.stefanini.io",
    "topaz-commission-api.apps.stefanini.io",
    "usa-mailremedy.stefanini.io",
    "usa.zabbix.stefanini.io",
    "validar.stefanini.io",
    "vesuvius.stefanini.io",
    "vitrine-latam.stefanini.io",
    "vitrine-teste.stefanini.io",
    "vitrine.stefanini.io",
    "voicecloud.stefanini.io",
    "vpn.stefanini.io",
    "webservice.stefanini.io",
    "webserviceauto.stefanini.io",
    "workplacev2.stefanini.io",
    "zabbix.msp.stefanini.io",
    "zammad-sandbox.pserpro.stefanini.io",
    "zammad.stefanini.io",
    "linkedin.com"
]

# Função para verificar headers de segurança
def check_security_headers(url):
    try:
        response = requests.get(url)
        print(f'{response.status_code}: {response.reason}\n {response.json()}')
        headers = response.headers
        issues = []

        # Verificações de headers comuns
        if 'Strict-Transport-Security' not in headers:
            issues.append('Strict-Transport-Security header is missing')
        if 'Content-Security-Policy' not in headers:
            issues.append('Content-Security-Policy header is missing')
        if 'X-Content-Type-Options' not in headers:
            issues.append('X-Content-Type-Options header is missing')
        if 'X-Frame-Options' not in headers:
            issues.append('X-Frame-Options header is missing')
        if 'X-XSS-Protection' not in headers:
            issues.append('X-XSS-Protection header is missing')

        return issues if issues else ['All security headers are present']
    except requests.RequestException as e:
        return [f'Error accessing {url}: {e}']

# Verificar todas as URLs e salvar resultados em um arquivo
with open('security_check_results.txt', 'w') as file:
    for url in urls:
        issues = check_security_headers(url)
        file.write(f'{url}:\n')
        for issue in issues:
            file.write(f'  - {issue}\n')
        file.write('\n')

print("Verificação concluída. Resultados salvos em 'security_check_results.txt'.")
