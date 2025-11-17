# Global Solution - Cybersecurity | ErgoMind

> Entrega da Global Solution 2025.2 para a disciplina de Cybersecurity.

Este repositório contém a validação prática dos conceitos de **DevSecOps** e **Codificação Segura** aplicados ao projeto **ErgoMind**. O objetivo é demonstrar, através de scripts em Python, a exploração ("ataque") e a correção ("defesa") de quatro vulnerabilidades críticas, além de indicar as ferramentas de CI/CD adequadas para detecção automática.

## 👨‍💻 Integrantes do Grupo (Turma 3ESPW)

* **Gabriela Trevisan** - RM99500
* **Eduardo Araujo** - RM99758
* **Rafael Franck** - RM550875

---

## 🎯 Objetivo do Projeto

O **ErgoMind** é uma plataforma de bem-estar e produtividade. Neste entregável de segurança, simulamos cenários onde a API e a infraestrutura do projeto poderiam ser comprometidas. Para cada cenário, apresentamos:
1.  **Código Vulnerável:** Demonstração da falha de segurança.
2.  **Código Corrigido:** Implementação das melhores práticas de defesa.
3.  **Detecção Automatizada:** Indicação da ferramenta (SAST, DAST, SCA) para o pipeline.

---

## 📂 Estrutura do Projeto

O projeto está dividido em pastas por tipo de vulnerabilidade:

```text

├── sql_injection/
│   ├── sql_injection.py       # Script vulnerável (Injeção de SQL)
│   └── sql_correcao.py        # Script corrigido (Prepared Statements)
├── bac/
│   ├── bac.py                 # Script vulnerável (Quebra de Controle de Acesso)
│   └── bac_correcao.py        # Script corrigido (Verificação de Privilégio)
├── command_injection/
│   ├── command_injection.py   # Script vulnerável (Shell=True)
│   └── ci_correcao.py         # Script corrigido (Lista de argumentos e sanitização)
└── insecure_deserialization/
    ├── insecure_deserialization.py # Script vulnerável (Pickle)
    └── id_correcao.py              # Script corrigido (JSON)
```

---

## 🛡️ Vulnerabilidades Analisadas
### 1. Injeção de SQL (SQL Injection)
- Contexto: API de Gestão de Usuários (SOA).
- Risco: Acesso indevido e vazamento de dados do banco de dados.
- Defesa: Uso de Prepared Statements (Consultas Parametrizadas) com o driver sqlite3.
- Detecção CI/CD: SAST (Static Analysis Security Testing).

### 2. Quebra de Controle de Acesso (Broken Access Control)
- Contexto: Visualização de Perfil de Usuário.
- Risco: Usuários acessando dados de outros usuários alterando o ID na URL.
- Defesa: Implementação de verificação de posse (verificar se o ID do usuário logado corresponde ao recurso solicitado).
- Detecção CI/CD: DAST (Dynamic Analysis Security Testing).

### 3. Injeção de Comando (Command Injection)
- Contexto: Ferramenta de diagnóstico de rede no servidor Linux.
- Risco: Execução remota de comandos (RCE) no servidor hospedeiro.
- Defesa: Remoção do parâmetro shell=True, uso de lista de argumentos no subprocess e sanitização de entrada.
- Detecção CI/CD: SAST (Static Analysis Security Testing).

### 4. Desserialização Insegura (Insecure Deserialization)
- Contexto: Carregamento de preferências de usuário.
- Risco: Execução de código malicioso ao reconstruir objetos serializados com pickle.
- Defesa: Substituição do formato pickle por JSON, que é seguro e não executável.
- Detecção CI/CD: SCA (Software Composition Analysis) ou SAST.

---

## 🚀 Como Executar
Certifique-se de ter o Python 3.x instalado.

1. Clone o repositório:
```bash
git clone [https://github.com/seu-usuario/gs2-cybersecurity.git](https://github.com/seu-usuario/gs2-cybersecurity.git)
cd gs2-cybersecurity
```

2. Instale as dependências: Este projeto utiliza o micro-framework Flask.
```bash
pip install flask
```

3. Execute os scripts: Navegue até a pasta da vulnerabilidade desejada e rode o arquivo. Exemplo para SQL Injection:
- Versão Vulnerável:
```bash
python sql_injection/sql_injection.py
# O servidor iniciará na porta 5001
```

- Versão Corrigida:

```bash
python sql_injection/sql_correcao.py
# O servidor iniciará na porta 5002
```

---

## ⚠️ Aviso Legal
Este repositório foi criado estritamente para fins educacionais como parte da avaliação da FIAP. Os códigos vulneráveis aqui demonstrados não devem ser utilizados em ambientes de produção.

---

Made with 🧡 by Team ErgoMind
