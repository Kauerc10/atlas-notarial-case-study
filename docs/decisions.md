# Decisões de engenharia

Este registro resume decisões estáveis que ajudam a explicar o produto sem expor sua implementação proprietária.

## ADR-001 — Isolamento por tenant é parte do domínio

**Status:** adotada.

O tenant participa de decisões de acesso e persistência. A alternativa de usar apenas filtros na interface foi descartada porque não protege contra chamadas diretas, erros de consulta ou mudanças futuras de tela.

## ADR-002 — O servidor é a fronteira de autorização

**Status:** adotada.

Estados do cliente são conveniências de experiência. Operações privilegiadas revalidam identidade, papel, tenant e escopo no servidor antes de acessar recursos sensíveis.

## ADR-003 — Compatibilidade é requisito de arquitetura

**Status:** adotada.

A transição para multi-tenancy precisa preservar dados, perfis e fluxos existentes. O caminho de evolução evita inferir pertencimento de dados antigos durante operações irreversíveis; primeiro vem a migração ou a confirmação explícita do contexto.

## ADR-004 — Exclusão irreversível requer um protocolo próprio

**Status:** adotada.

Excluir um tenant não é uma ação comum de interface. O fluxo exige intenção verificável, reautenticação recente, validação server-side, bloqueio durante o processamento e recibo mínimo de auditoria.

## ADR-005 — O formulário público não é uma base de dados

**Status:** adotada.

Solicitações de demonstração não precisam criar uma nova fonte de dados operacionais. O fluxo valida e encaminha a mensagem ao atendimento, reduzindo retenção desnecessária dentro da aplicação.

## ADR-006 — Divulgação pública tem uma fronteira explícita

**Status:** adotada.

O case study deve demonstrar critério técnico, não entregar um mapa operacional. Por isso, não inclui código, credenciais, estruturas de dados, identificadores de ambiente, rotas internas ou procedimentos detalhados de segurança.
