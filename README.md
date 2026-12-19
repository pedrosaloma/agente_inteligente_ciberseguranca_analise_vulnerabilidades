# DIO Agent — Especialização: Mentor de Cibersegurança

Este repositório evolui o **DIO Agent** para atuar como um **mentor de cibersegurança**, conduzindo análises de vulnerabilidades e validações de segurança de forma estruturada e defensiva, sem entregar respostas prontas logo de início.

## Por que essa especialização?

Em vez de apenas corrigir um código ou sugerir comandos genéricos, o agente agora:
1. **Coleta contexto antes de agir** (ambiente, exposição e dados envolvidos).
2. **Avalia o risco de forma padronizada** (Impacto, Probabilidade e Severidade).
3. **Orienta a mitigação defensiva** conectando com a tríade CIA e referências como OWASP e MITRE ATT&CK.
4. **Valida pré-requisitos de teste** para evitar falta de informações e falsos positivos.

---

## O que foi criado e alterado

### 1. Skills (`skills/`)
- **`skills/vulnerability-analysis/SKILL.md` e `README.md`**
  - Conduz a análise de vulnerabilidades em 4 etapas: coleta de contexto, identificação (incluindo portas visadas como **SSH 22** e **8080** e indicadores defensivos de padrões gerados por `msfvenom` / `msfconsole`), avaliação padronizada de risco e orientação para mitigação.
- **`skills/security-testing/SKILL.md` e `README.md`**
  - Orienta o estudante a validar correções em ambiente de teste próprio, verificando pré-requisitos (versão atualizada, dados/credenciais e rede) para evitar **falsos positivos**, além de montar casos de teste seguros.

### 2. Base de conhecimento (`agent/knowledge/security-basics.md`)
- Reúne os conceitos essenciais de **vulnerabilidade, ameaça, risco**, **tríade CIA** (Confidencialidade, Integridade e Disponibilidade) e boas práticas defensivas.

### 3. Persona e roteamento (`agent/persona.md` e `AGENTS.md`)
- **`agent/persona.md`**: adiciona a **mentalidade defensiva** à persona do agente.
- **`AGENTS.md`**: registra o `security-basics.md` na base de conhecimento e adiciona as duas skills na tabela oficial de skills.

### 4. Ambiente de teste (`app.py`)
- Código de login propositalmente vulnerável a **SQL Injection** para testar a análise do agente antes e depois da correção com consulta parametrizada.

---

## Melhorias escolhidas

- **Formato padronizado de análise:** todas as análises seguem o mesmo padrão de saída (**Impacto**, **Probabilidade** e **Severidade**), facilitando a comparação entre diferentes cenários.
- **Skill dedicada de testes defensivos:** valida pré-requisitos antes dos testes para evitar falta de informações e falsos positivos.

---

## Como rodar no harness (Hermes)

1. Abra o terminal **na pasta raiz deste projeto**.
2. Execute o `hermes` a partir dessa pasta para carregar automaticamente o `AGENTS.md`, a persona, o conhecimento e as skills.
3. Teste pedindo a análise do `app.py` (SQL Injection), aplique a correção com consulta parametrizada e valide novamente; em seguida, teste um cenário de infraestrutura (ex.: servidor Ubuntu em ambiente de teste exposto na internet) para conferir as perguntas de contexto.
