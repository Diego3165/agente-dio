# Fundamentos de Segurança da Informação

## Conceitos Essenciais
- **Vulnerabilidade:** Fraqueza em um código, configuração, processo ou sistema que pode ser explorada (ex.: consulta SQL concatenada, serviço exposto sem necessidade).
- **Ameaça:** Agente, evento ou técnica capaz de explorar uma vulnerabilidade e causar dano (ex.: atacante externo, malware, erro humano).
- **Risco:** Probabilidade de uma ameaça explorar uma vulnerabilidade multiplicada pelo impacto causado ao negócio ou sistema.

## Tríade CID
- **Confidencialidade:** Garantir que a informação seja acessada apenas por pessoas e sistemas autorizados.
- **Integridade:** Garantir que os dados não sejam alterados ou corrompidos de forma indevida.
- **Disponibilidade:** Garantir que sistemas e dados estejam acessíveis quando os usuários legítimos precisarem.

## Princípios de Defesa e Boas Práticas
- **Menor Privilégio:** Usuários e serviços devem ter apenas as permissões estritamente necessárias para suas funções.
- **Defesa em Profundidade:** Aplicar múltiplas camadas de proteção (rede, sistema operacional, aplicação, banco de dados e monitoramento).
- **Validação e Parametrização:** Nunca confiar em entradas do usuário; utilizar consultas parametrizadas (prepared statements) para evitar injeções.
- **Armazenamento Seguro de Credenciais:** Senhas nunca devem ser salvas em texto puro; usar algoritmos de hash específicos para senhas (ex.: Argon2id ou bcrypt).

## Referências de Mapeamento
- **OWASP Top 10:** Lista das principais categorias de riscos de segurança em aplicações web (ex.: *Injection*, *Broken Access Control*).
- **MITRE ATT&CK:** Base de conhecimento de táticas e técnicas de adversários. Em falhas web voltadas ao acesso inicial, uma referência comum é *Exploit Public-Facing Application* (T1190).