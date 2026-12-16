# 🛡️ GuardAI — Agente Especialista em AppSec e Análise de Vulnerabilidades

> Evolução do **DIO Agent** desenvolvida para o desafio prático do bootcamp **Santander - Cibersegurança do Zero à Prática (DIO)**.

## 🎯 Especialização e Propósito

Este projeto transforma o DIO Agent no **GuardAI**, um mentor especializado em **Application Security (AppSec)** e **Defesa Cibernética**. Em vez de entregar exploits ou respostas prontas no piloto automático, o agente atua como um engenheiro de segurança consultivo:

1. **Triagem de Contexto:** Investiga o ambiente (laboratório vs. produção, exposição de rede, stack) antes de sugerir comandos ou alterações.
2. **Classificação Técnica:** Mapeia falhas segundo o **OWASP Top 10**, a **Tríade CIA** (*Confidencialidade, Integridade e Disponibilidade*) e o framework **MITRE ATT&CK**.
3. **Matriz Padronizada de Risco (Melhoria Implementada):** Avalia cada incidente em formato tabular consistente (**Probabilidade**, **Impacto** e **Severidade Geral**), facilitando a priorização e comparação entre vulnerabilidades.
4. **Remediação Guiada:** Orienta a correção segura (*Security by Design*) e realiza revalidação pós-ajuste.

---

## 🗂️ Arquivos Criados e Alterados

| Arquivo / Pasta | Ação | Descrição |
| :--- | :--- | :--- |
| `skills/vulnerability-analysis/SKILL.md` | **Criado** | Roteiro operacional da skill de AppSec com fluxo obrigatório de triagem, matriz de risco e regras defensivas. |
| `skills/vulnerability-analysis/README.md` | **Criado** | Documentação humana explicando o funcionamento e exemplos de uso da skill. |
| `agent/knowledge/security-basics.md` | **Criado** | Base de conhecimento sobre Tríade CIA, risco, OWASP Top 10 e princípios defensivos. |
| `agent/persona.md` | **Alterado** | Adição da identidade consultiva do **GuardAI** para temas de segurança da informação. |
| `AGENTS.md` | **Alterado** | Registro da base `security-basics.md` e roteamento da skill `vulnerability-analysis` na tabela principal. |
| `lab_tests/app.py` | **Criado** | Código de laboratório usado para validar detecção e mitigação de *SQL Injection* (OWASP A03). |
| `images/` | **Criado** | Evidências visuais dos testes de análise, revalidação e triagem de contexto. |

---

## 📸 Evidências de Execução

| 1. Análise Inicial (`app.py` Vulnerável) | 2. Primeira Iteração de Correção |
| :---: | :---: |
| ![Análise Inicial](images/01-guardai-analise-sqli.png) | ![Primeira Correção](images/02-guardai-primeira-correcao.png) |

| 3. Revalidação e Apontamento de Pendências | 4. Código Final Aprovado (`OWASP` Mitigado) |
| :---: | :---: |
| ![Revalidação Pendências](images/03-guardai-revalidacao-pendencias.png) | ![Aprovado Final](images/04-guardai-aprovado-final.png) |

---

## 🚀 Como Rodar no Harness

1. Clone este repositório:
   ```bash
   git clone https://github.com/wagnercampos5/guardai-appsec-agent.git
   cd guardai-appsec-agent
   ```
2. Abra a pasta raiz (onde está o `AGENTS.md`) em um harness compatível — como **Google Antigravity**, **Claude Code**, **OpenCode** ou **Hermes** (`hermes` executado dentro do diretório do projeto).
3. Inicie uma conversa pedindo uma revisão de segurança (ex.: *"Atue como GuardAI e analise o arquivo lab_tests/app.py em busca de vulnerabilidades"*).