# Meu Sistema Docker

Projeto desenvolvido para a atividade de Ambiente de Software.

## Tecnologias utilizadas

- Python 3.11
- Flask
- Docker

## Estrutura do projeto

- app.py: aplicação Python com Flask.
- requirements.txt: dependências do projeto.
- Dockerfile: instruções para construir a imagem Docker.

## Questão 1 - Dockerfile

O Dockerfile utiliza a imagem python:3.11-slim,
define /app como diretório de trabalho,
copia o requirements.txt e instala as dependências.
Depois copia os arquivos da aplicação,
informa a porta 5000 e executa o app.py.

## Questão 2 - Comandos Docker

### a) Construir a imagem

docker build -t meu-sistema:1.0 .

### b) Criar e executar o container

docker run -d --name sistema-web -p 8080:5000 meu-sistema:1.0

### c) Listar containers em execução

docker ps

### d) Visualizar os logs

docker logs sistema-web

### e) Parar o container

docker stop sistema-web

### f) Remover o container

docker rm sistema-web

## Questão 3 - Entendendo o Docker

### a) Diferença entre imagem e container

A imagem Docker é um modelo que contém tudo
que é necessário para executar uma aplicação.
O container é a execução dessa imagem,
funcionando de forma isolada.

### b) Alteração no app.py

A alteração não apareceu porque o container
utilizou uma imagem antiga, que ainda contém
a versão anterior do arquivo.

Para resolver, é necessário construir novamente
a imagem com o comando docker build e depois
criar e executar um novo container utilizando
a imagem atualizada.
