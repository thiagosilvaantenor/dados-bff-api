# Plataforma de Análise de Dados Cross - BFF API

`Repositório com o backend (Backend For Frontend) e infraestrutura Cloud do projeto de estudos.`<br>
`Desenvolvido para aplicar conceitos corporativos de Serverless, testes unitários e arquitetura distribuída.`

<div align="center">
  
<h3> Backend & Cloud (2026) </h3>
  
![Python Badge](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![AWS Badge](https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazon-aws&logoColor=white)
![Pytest Badge](https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)

</div>

`Conteúdos focados:` 
- `Arquitetura Serverless com AWS Lambda e API Gateway (Function URLs),`
- `Armazenamento de objetos no Amazon S3 e geração de Presigned URLs,`
- `Padrão BFF (Backend For Frontend),`
- `Testes Unitários de nuvem utilizando Pytest e Moto (Mock AWS).`

## Índice
=================
* [Título](#plataforma-de-análise-de-dados-cross---bff-api)
   * [Índice](#índice)
   * [Proposta do projeto](#proposta-do-projeto)
   * [Tecnologias](#tecnologias)
   * [Status do projeto](#status-do-projeto)
   * [Agradecimentos](#agradecimentos)
   * [Autor](#autor)
## Proposta do projeto
Este projeto é uma iniciativa pessoal para estudar e replicar uma arquitetura corporativa de alta escalabilidade com custo zero (AWS Free Tier). A plataforma permite o upload e processamento assíncrono de arquivos CSV.

Este repositório contém a camada **BFF (Backend for Frontend)**. Ele é responsável por intermediar a comunicação segura entre a nuvem e os Micro Frontends.

**🔗 Ecossistema do Projeto (Outros Repositórios):**
- 🏠 [App Shell (Host)](https://github.com/thiagosilvaantenor/dados-app-shell)
- 📤 [MFE Upload (Remote)](https://github.com/thiagosilvaantenor/dados-mfe-upload)
- 📊 [MFE Dashboard (Remote)](https://github.com/thiagosilvaantenor/dados-mfe-dashboard)

# Tecnologias
- Linguagem
  - [Python 3.x](https://www.python.org/)
- Cloud & Infraestrutura
  - [AWS S3](https://aws.amazon.com/pt/s3/)
  - [AWS Lambda](https://aws.amazon.com/pt/lambda/)
- Testes & Ferramentas
  - [Boto3 (AWS SDK)](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html)
  - [Pytest](https://docs.pytest.org/)
  - [Moto (AWS Mock)](http://docs.getmoto.org/) 

# Status do projeto
🚧 Em andamento 🚧

- [x] Configuração do ambiente e TDD.
- [x] Lambda de geração de Presigned URL (S3) com testes de CORS e validação 400.
- [ ] Lambda de processamento de arquivos (S3 Trigger).
- [ ] Integração com DynamoDB.

## Agradecimentos
Agradeço a todos os professores da FATEC Zona Leste por toda a base fundamental de desenvolvimento de sistemas, que me permite hoje explorar arquiteturas em nuvem e padrões avançados de engenharia de software de forma autônoma.

## Autor

<div align="center">
<a href="https://www.linkedin.com/in/thiago-antenor/">
<img style="border-radius: 50%;" src="https://avatars.githubusercontent.com/u/99970279?v=4" width="100px;" alt="foto do autor"/>
 <br />
 <sub><b>Thiago Silva Antenor</b></sub></a> <a href="https://www.linkedin.com/in/thiago-antenor/" title="Linkedin"> 🧑🏾‍💻</a>

Feito por Thiago Silva Antenor 👨🏾‍💻 Entre em contato!

[![Linkedin Badge](https://img.shields.io/badge/-Thiago-blue?style=flat-square&logo=Linkedin&logoColor=white&link=https://www.linkedin.com/in/thiago-antenor/)](https://www.linkedin.com/in/thiago-antenor/) 
[![Gmail Badge](https://img.shields.io/badge/-thiagoantenor31@gmail.com-c14438?style=flat-square&logo=Gmail&logoColor=white&link=mailto:thiagoantenor31@gmail.com)](mailto:thiagoantenor31@gmail.com)
</div>
