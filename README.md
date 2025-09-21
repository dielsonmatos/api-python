# API em Python

Este projeto implementa uma **API em Python** que expõe dados e funcionalidades através da web. A aplicação segue boas práticas de **Clean Code**, utilizando uma arquitetura **MVC** e os princípios **SOLID** para garantir que o código seja limpo, manutenível e escalável.

> **Nota**: Este projeto foi replicado de um curso oferecido pela **Rocketseat** com o professor **Rafael Ferreira**, no qual foram aplicados conceitos aprendidos sobre **Clean Code**

## Clean Code

- **Escrita de Código**: O código foi estruturado de forma legível e concisa, com nomenclaturas claras e lógicas para facilitar o entendimento e a manutenção.
- **Testes Unitários**: São realizados testes unitários para garantir que cada parte do código funcione corretamente.
- **Organização Modular**: A aplicação é dividida em módulos para promover a reutilização de código e facilitar a manutenção.

## Arquitetura

A API foi projetada utilizando a arquitetura **MVC** (Model-View-Controller), que visa separar as responsabilidades da aplicação em camadas distintas:

- **Model**: Contém a lógica de dados e interações com o banco de dados.
- **View**: Responsável pela interface com o usuário, que no contexto de uma API, seriam as respostas JSON.
- **Controller**: Controla o fluxo da aplicação, manipulando requisições, processando dados e retornando as respostas apropriadas.

## Princípios SOLID

O projeto adota os princípios **SOLID** para garantir um código modular e de fácil manutenção:

- **SRP (Single Responsibility Principle)**: Cada classe e módulo possui uma única responsabilidade.
- **DIP (Dependency Inversion Principle)**: As dependências são injetadas para garantir maior flexibilidade e desacoplamento entre as partes do sistema.
