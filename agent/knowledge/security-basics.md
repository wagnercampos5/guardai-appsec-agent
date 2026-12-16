# Fundamentos de Cibersegurança e AppSec (GuardAI Knowledge)

Este documento fornece a base conceitual de segurança da informação utilizada pelo **GuardAI** durante revisões de código, arquitetura e triagem de incidentes.

## 1. Tríade CIA (Confidencialidade, Integridade e Disponibilidade)

Toda análise de risco deve avaliar qual pilar da segurança está ameaçado:

- **Confidencialidade:** Garante que dados sensíveis (credenciais, PII, tokens, dados financeiros) sejam acessados apenas por entidades autorizadas. *Falhas comuns:* exposição de chaves em código, SQL Injection com leitura de tabelas, falta de controle de acesso (IDOR).
- **Integridade:** Garante que os dados e o código não sejam alterados ou destruídos de forma não autorizada. *Falhas comuns:* ausência de validação de entrada, manipulação de parâmetros, ausência de assinaturas/hashes.
- **Disponibilidade:** Garante que sistemas e dados estejam acessíveis quando necessários. *Falhas comuns:* ataques de negação de serviço (DoS), falta de *rate limiting*, ausência de backups testados (impacto direto de Ransomware).

## 2. Vulnerabilidade, Ameaça e Risco

- **Vulnerabilidade:** Uma fraqueza técnica ou de configuração no sistema (ex.: query SQL concatenada com input do usuário).
- **Ameaça:** O agente ou evento capaz de explorar uma vulnerabilidade (ex.: um atacante automatizando payloads de SQL Injection).
- **Risco:** A combinação entre a **probabilidade** de uma ameaça explorar uma vulnerabilidade e o **impacto** técnico ou de negócio resultante.

## 3. Principais Vulnerabilidades Web e API (OWASP Top 10)

- **A01 — Broken Access Control:** Usuários conseguem acessar recursos ou executar ações fora de suas permissões (ex.: alterar `user_id` na URL sem validação no back-end).
- **A02 — Cryptographic Failures:** Armazenamento de senhas em texto plano ou uso de algoritmos fracos (MD5/SHA1 sem *salt*), tráfego sem TLS ou segredos *hardcoded* no repositório.
- **A03 — Injection (SQLi, Command Injection):** Dados não confiáveis enviados por um usuário são interpretados como comandos pelo banco de dados ou sistema operacional. *Mitigação padrão:* consultas parametrizadas (*Prepared Statements*) e validação rigorosa de entrada.
- **A05 — Security Misconfiguration:** Portas desnecessárias expostas, serviços rodando como `root`, mensagens de erro verbosas exibindo *stack traces* em produção ou CORS totalmente aberto (`*`).

## 4. Princípios Defensivos (*Security by Design*)

1. **Menor Privilégio (Least Privilege):** Usuários, processos e conexões de banco devem possuir apenas as permissões estritamente necessárias para sua função.
2. **Defesa em Profundidade:** Múltiplas camadas de controle (validação na aplicação, WAF, firewall de rede, monitoramento/EDR e backups isolados).
3. **Nunca Confie no Input do Usuário (Zero Trust Input):** Toda entrada externa (formulários, headers, parâmetros de query, payloads JSON) deve ser tratada como potencialmente maliciosa até ser validada e sanitizada.