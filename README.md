# 🛡️ GuardAI Mentor — Especialização em Cibersegurança e AppSec

Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para atuar como **mentor de cibersegurança e AppSec** em laboratórios locais. Em vez de responder direto com comandos cegos ou código pronto, o agente coleta contexto, avalia risco (tríade CID, probabilidade e severidade) e conduz o raciocínio antes de aplicar correções.

> ⚠️ **Aviso de laboratório:** Todos os testes deste projeto foram feitos em ambiente local/isolado, com código de laboratório (`agent/app.py`) e dados fictícios.

---

## 🎯 Por que especializar o agente?

Em análises de segurança com IA genérica, é comum receber correções diretas sem avaliar exposição, impacto ou motivo técnico da falha. O **GuardAI Mentor** foi especializado via arquivos Markdown (sem retreinamento do modelo) para:

- Fazer perguntas de contexto (ex.: isolamento do ambiente e efeito da interpolação SQL) antes de alterar código.
- Avaliar risco com **Confidencialidade, Integridade e Disponibilidade (CID)**, **Probabilidade** e **Severidade geral**.
- Conectar achados a **CWE-89**, **OWASP Injection** e ao recorte aplicável de **MITRE ATT&CK** (ex.: `T1190` apenas quando há superfície exposta).
- Reforçar defesa em profundidade (alertando que consulta parametrizada mitiga SQL Injection, mas não resolve senha em texto puro).

---

## 📁 Arquivos criados e alterados

- `AGENTS.md`: registro da base de conhecimento (`agent/knowledge/security-basics.md`) e da skill `Mentor de Segurança` (`skills/security-mentor/SKILL.md`).
- `agent/persona.md`: postura socrática e foco defensivo em segurança.
- `agent/knowledge/security-basics.md`: conceitos de vulnerabilidade, ameaça, risco, tríade CID, mitigação e mapeamentos.
- `skills/security-mentor/SKILL.md`: roteiro de perguntas de contexto, avaliação de risco e validação.
- `agent/app.py`: correção de `fazer_login` de SQL com `f-string` (`SELECT *`) para consulta parametrizada (`SELECT 1 ... WHERE username = ? AND password = ?`) com `try/finally` para fechar a conexão.
- `.gitignore`: exclusão de caches Python (`__pycache__/`, `*.py[cod]`), bancos SQLite locais (`*.db`, `*.sqlite`, `*.sqlite3`), logs e arquivos do harness.

---

## 🚀 Como rodar o GuardAI Mentor no Hermes

1. **Instale o Hermes:** siga a documentação oficial do [Hermes](https://hermes-agent.nousresearch.com/docs) para instalar o harness no seu sistema.
2. **Clone este repositório (com o GuardAI Mentor):**
   ```bash
   git clone https://github.com/Diego3165/agente-dio.git
   cd agente-dio
   ```
3. **Garanta o `hermes` no `PATH` (opcional, Windows PowerShell):** se o comando não for reconhecido, feche e reabra o PowerShell (o instalador já adiciona o Hermes ao `PATH`, mas janelas antigas não enxergam a mudança). Se ainda não funcionar, adicione ao `PATH` da sessão a pasta onde o Hermes foi instalado (no meu ambiente, por exemplo, foi `%LOCALAPPDATA%\hermes\bin`):
   ```powershell
   $env:PATH += ";$env:LOCALAPPDATA\hermes\bin"
   ```
   Esse ajuste vale só para a janela atual. Se a pasta no seu computador for outra, use o caminho dela no lugar de `%LOCALAPPDATA%\hermes\bin`.
4. **Rode o agente na raiz do projeto:**
   ```bash
   hermes
   ```
   Em seguida, peça a análise do `agent/app.py` (ex.: *"Analise o arquivo app.py deste laboratório como especialista em AppSec..."*). *(A versão atual de `agent/app.py` já está corrigida contra SQL Injection; o agente validará a correção e poderá sugerir melhorias como hash de senha.)*

---

## 💡 Melhoria escolhida e comparativo (Antes × Depois)

- **Melhoria escolhida:** fluxo socrático com **perguntas de contexto interativas**, **avaliação de risco estruturada (CID + probabilidade + severidade)** e **validação em banco SQLite temporário** após a correção.
- **Antes:** resposta direta sobre SQL Injection, bypass e CID, sem etapa prévia de contexto.
- **Depois:** perguntas sobre isolamento e interpolação SQL, retenção da correção até resposta do usuário, validação de credenciais/senha inválida/apóstrofo em `agent/app.py` e ressalva sobre armazenamento de senha.

---

## 🔍 Limitações e próximos passos

- A consulta parametrizada mitiga SQL Injection, mas não substitui hash forte de senhas (ex.: Argon2id ou bcrypt) nem testes automatizados.

---

## 🙏 Créditos e repositório base

- Laboratório **GuardAI: Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades** (Bootcamp Santander Cibersegurança — [DIO](https://www.dio.me/)).
- Repositório base original: [DIO Agent](https://github.com/digitalinnovationone/dio-agent)

  ```bash
  git clone https://github.com/digitalinnovationone/dio-agent.git
  cd dio-agent
  ```
