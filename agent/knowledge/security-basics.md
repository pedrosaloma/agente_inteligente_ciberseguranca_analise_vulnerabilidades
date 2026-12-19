# Fundamentos de Cibersegurança

Este arquivo reúne os conceitos essenciais que o **DIO Agent** usa para orientar estudantes em análises de vulnerabilidades e boas práticas defensivas.

## Conceitos-chave

- **Vulnerabilidade:** Uma fraqueza em um sistema, código, configuração ou processo que pode ser explorada (ex.: consulta SQL montada por concatenação de strings).
- **Ameaça:** Qualquer agente ou evento com potencial de explorar uma vulnerabilidade e causar dano (ex.: um atacante automatizado varrendo portas expostas na internet).
- **Risco:** A combinação da **probabilidade** de uma ameaça explorar uma vulnerabilidade com o **impacto** que isso causaria ao negócio ou aos dados.

## Tríade CIA (Confidencialidade, Integridade e Disponibilidade)

Toda análise de segurança deve avaliar qual pilar da tríade está em risco:

1. **Confidencialidade:** Garantir que apenas pessoas ou sistemas autorizados tenham acesso à informação (ex.: evitar vazamento de senhas ou dados pessoais).
2. **Integridade:** Garantir que os dados e sistemas não sejam alterados de forma indevida ou sem autorização (ex.: impedir que um atacante modifique registros no banco).
3. **Disponibilidade:** Garantir que o sistema e os dados estejam acessíveis quando necessários (ex.: proteger contra indisponibilidade ou negação de serviço).

## Boas práticas defensivas

- **Validação e sanitização de entradas:** Nunca confie em dados vindos do usuário; use consultas parametrizadas (prepared statements) em bancos de dados.
- **Princípio do menor privilégio:** Conceda apenas as permissões mínimas necessárias para cada usuário, serviço ou processo.
- **Superfície de ataque reduzida:** Feche portas, serviços e endpoints que não são estritamente necessários, especialmente em servidores expostos à internet.
- **Defesa em profundidade:** Não dependa de uma única camada de proteção; combine firewall, autenticação forte, logs e atualizações contínuas.
