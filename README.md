# Security Headers Checker

Este projeto é uma ferramenta para verificar cabeçalhos de segurança em uma lista de URLs. Ele utiliza o Selenium para automatizar a interação com o site [securityheaders.com](https://securityheaders.com/) e gerar relatórios em formato CSV, trazendo as seguintes informações: url, score, site, ip_address, report_time, headers, advanced e warning.

## Autor
- [Danilo Gansauskas](mailto:danilo.carandina@gmail.com)

## Requisitos

- Python 3.12 ou superior
- Poetry para gerenciamento de dependências

## Instalação


1. **Clone o repositório:**

```bash
git clone https://git.stefanini.io/msp/security_headers_checker
cd security_headers_checker
```


2. **Instale o Poetry:**

Se o Poetry não estiver instalado, você pode instalá-lo seguindo as instruções no [site oficial](https://python-poetry.org/).


3. **Instale as dependências:**

No diretório do projeto, execute:

```bash
poetry install
```

Isso irá instalar todas as dependências listadas no arquivo pyproject.toml.

## Como usar


1. **Prepare o arquivo de entrada:**

Crie um arquivo Excel chamado **`urls.xlsx`** no diretório input.
Assegure-se de que o arquivo tenha uma planilha chamada **`URL`** contendo uma coluna denominada URL com as URLs que você deseja verificar.


2. **Execute o script:**

Com o ambiente virtual do Poetry ativado, execute o script principal:

```bash
poetry run python security_headers_checker.py
```

Certifique-se de substituir `security_headers_checker.py` pelo nome do arquivo Python principal, caso ele seja diferente.

1. **Visualize o relatório:**

Após a execução, o relatório será salvo no diretório output com o nome **security_headers_report_<DATA_ATUAL>.csv**.
Abra o arquivo CSV para visualizar os resultados das verificações de cabeçalhos de segurança.

## Notas

O script utiliza o modo headless do Chrome para realizar as verificações, garantindo que a execução seja feita em segundo plano sem abrir uma janela do navegador.
O ChromeDriver é instalado automaticamente pela biblioteca chromedriver-autoinstaller, garantindo compatibilidade com a versão do Chrome instalada em seu sistema.

## Contribuição

Sinta-se à vontade para abrir issues ou enviar pull requests para melhorias ou correções.

## Licença

Este projeto está licenciado sob a licença MIT - veja o arquivo [LICENSE](https://sai-library.saiapplications.com/saiappgen/LICENSE) para mais detalhes. (revisar esse item com o time)