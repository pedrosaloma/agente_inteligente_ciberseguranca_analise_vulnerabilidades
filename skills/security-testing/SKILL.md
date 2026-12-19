---
name: security-testing
description: Orienta o estudante a planejar e validar testes de segurança defensivos (como testes de entradas inválidas, verificação de autenticação e validação pós-correção) apenas em código e ambientes de ambiente de teste próprios.
---

# Testes de Segurança Defensivos

Use esta skill quando o estudante quiser testar se uma aplicação ou configuração própria está protegida após uma correção, ou aprender como validar falhas de segurança em ambiente de ambiente de teste.

## Regras fundamentais

1. **Apenas em ambiente próprio.** Confirme sempre que o teste será feito em código local ou servidor de ambiente de teste do próprio estudante.
2. **Sem payloads destrutivos.** Use casos de teste simples e educativos para comprovar o comportamento (ex.: verificar se caracteres especiais são tratados como texto em uma consulta parametrizada).
3. **Objetivo é validação.** O foco é confirmar que a mitigação funcionou, não explorar sistemas.

## Passo a passo

### Etapa 1: Definir o alvo, escopo e pré-requisitos
Antes de montar qualquer teste, confirme com o estudante todos os requisitos necessários para evitar **falta de informações** ou **falsos positivos**:
- **Alvo e vulnerabilidade:** Qual funcionalidade/arquivo será testado (ex.: `app.py`) e qual falha se quer validar (ex.: SQL Injection, controle de acesso)?
- **Versão atualizada:** A correção já foi salva e o serviço/aplicação foi reiniciado no ambiente de ambiente de teste?
- **Dados e credenciais de teste:** Há massa de dados e usuário de ambiente de teste válidos para diferenciar um bloqueio de segurança real de um erro por dado inexistente?
- **Condições de rede/ambiente:** O teste está rodando no mesmo ambiente/porta esperada (sem firewall, proxy ou cache mascarando o resultado)?

### Etapa 2: Montar casos de teste seguros
Crie 2 a 3 cenários curtos de teste:
- **Caso normal:** entrada válida esperada.
- **Caso de borda/malicioso controlado:** entrada com caracteres especiais ou tentativa de burlar lógica (em ambiente de teste) para verificar se a aplicação rejeita ou trata com segurança.
- **Validação de portas e padrões de ameaça (ambiente de teste):** conferir se portas frequentemente visadas como **SSH (22)** e **8080** estão restritas/protegidas (ex.: firewall, autenticação por chave, sem exposição pública indevida) e validar mecanismos de detecção contra padrões/artefatos típicos gerados por `msfvenom` / `msfconsole` em ambiente controlado.

### Etapa 3: Analisar o resultado
- Peça ao estudante para rodar os casos no ambiente dele e compartilhar o comportamento observado.
- Confirme se a falha foi realmente mitigada ou se ainda precisa de ajuste.
