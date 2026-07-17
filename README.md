# 🏋️ Nara Fit

Sistema de gerenciamento de alunos para academia desenvolvido em **Python**, permitindo o cadastro de alunos, cálculo automático do Índice de Massa Corporal (IMC), classificação do estado nutricional e geração de estatísticas gerais.

---

## 📋 Sobre o Projeto

O **Nara Fit** foi desenvolvido com o objetivo de auxiliar no controle de alunos de uma academia por meio de um sistema simples executado no terminal.

O programa permite cadastrar alunos, calcular automaticamente o IMC, listar todos os cadastros realizados e visualizar estatísticas da academia.

---

## ✨ Funcionalidades

- ✅ Cadastro de alunos
- ✅ Validação de entradas do usuário
- ✅ Cálculo automático do IMC
- ✅ Classificação do IMC
- ✅ Listagem completa dos alunos cadastrados
- ✅ Estatísticas gerais da academia
- ✅ Menu interativo no terminal

---

## 📊 Classificação do IMC

| IMC | Classificação |
|------|---------------|
| Menor que 18.5 | Abaixo do peso |
| Entre 18.5 e 24.9 | Peso normal |
| Entre 25 e 29.9 | Sobrepeso |
| 30 ou mais | Obeso |

---

## 📂 Estrutura do Projeto

```
Projeto-Nara-Fit/
│
├── main.py
└── README.md
```

---

## 🚀 Tecnologias Utilizadas

- Python 3
- Estruturas de dados (Dicionários e Listas)
- Funções
- Estruturas de repetição
- Estruturas condicionais
- Tratamento de exceções (`try` e `except`)

---

## ⚙️ Como Executar

### 1. Clone o repositório

```bash
git clone https://github.com/Vitorjsouza/Projeto-Nara-Fit.git
```

### 2. Entre na pasta

```bash
cd Projeto-Nara-Fit
```

### 3. Execute o programa

```bash
python main.py
```

ou

```bash
python3 main.py
```

---

## 💻 Menu do Sistema

Ao iniciar o programa será exibido o seguinte menu:

```
1 - Cadastrar novo aluno
2 - Listar todos os alunos
3 - Ver estatísticas da academia
4 - Sair
```

---

## 📝 Cadastro de Alunos

Durante o cadastro são solicitadas as seguintes informações:

- Nome
- Idade
- Peso (kg)
- Altura (metros ou centímetros)

Após o cadastro, o sistema calcula automaticamente:

- IMC
- Classificação do IMC

---

## 📈 Estatísticas

O sistema apresenta automaticamente:

- Total de alunos cadastrados
- Média de idade
- Aluno mais velho
- Aluno mais novo
- Quantidade de alunos:
  - Abaixo do peso
  - Peso normal
  - Sobrepeso
  - Obesos

---

## ✔️ Validações

O programa realiza validações para evitar erros durante a execução.

Entre elas:

- Nome não pode estar vazio.
- Idade deve ser maior que zero.
- Peso deve ser maior que zero.
- Altura deve ser maior que zero.
- Apenas valores numéricos são aceitos onde necessário.

---

## 📸 Exemplo de Execução

```
#################### BEM-VINDO À ACADEMIA NARA FIT ####################

1 - Cadastrar novo aluno
2 - Listar todos os alunos
3 - Ver estatísticas da academia
4 - Sair

Escolha uma opção: 1

Digite o nome do aluno(a): João
Digite a idade: 25
Digite o peso (kg): 80
Digite a altura (m): 1.80

Cadastrado com sucesso!
```

---

## 🎯 Objetivos de Aprendizagem

Este projeto foi desenvolvido para praticar conceitos fundamentais de Python, como:

- Organização de código em funções
- Manipulação de listas e dicionários
- Entrada e saída de dados
- Estruturas condicionais
- Estruturas de repetição
- Tratamento de exceções
- Modularização do código

---

## 👨‍💻 Autor

**Vitor José Souza**

GitHub:
https://github.com/Vitorjsouza

---

## 📄 Licença

Este projeto foi desenvolvido para fins educacionais e de aprendizado.
