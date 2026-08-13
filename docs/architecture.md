# Arquitetura

## Contexto arquitetural

O Atlas Notarial é uma aplicação web para rotinas cartoriais que combina ferramentas operacionais, colaboração e administração. A arquitetura foi evoluída para atender múltiplos cartórios sem transformar o tenant em uma preferência meramente visual.

O princípio central é simples: a identidade é centralizada; a autoridade é revalidada no servidor; e os dados operacionais mantêm uma fronteira explícita por cartório.

## Contextos de dados

| Contexto | Abrange | Responsabilidade |
| --- | --- | --- |
| Central | Identidade, perfis, cadastro de tenants, configuração e auditoria mínima | Aplicar políticas globais e manter referências administrativas. |
| Operacional por tenant | Dados e índices associados à rotina de um cartório | Conter o contexto de trabalho de cada organização. |
| Público | Landing, documentos informativos e solicitação de demonstração | Apresentar o produto sem transformar o formulário em base de dados da aplicação. |

Essa divisão não elimina todo risco por si só. Ela torna as fronteiras explícitas para que autorização, regras de dados e testes possam verificar o mesmo contrato.

## Fluxo de uma operação privilegiada

```mermaid
sequenceDiagram
    participant U as Usuário
    participant W as Aplicação web
    participant S as Fronteira server-side
    participant I as Serviço de identidade
    participant D as Dados do contexto autorizado

    U->>W: Solicita uma operação
    W->>S: Envia intenção e credencial de sessão
    S->>I: Valida identidade e sessão
    S->>S: Revalida papel, tenant e escopo
    alt contexto autorizado
        S->>D: Executa somente a operação permitida
        D-->>S: Resultado
        S-->>W: Resposta mínima necessária
    else contexto ausente ou incompatível
        S-->>W: Recusa controlada
    end
```

## Fronteiras de implementação

### Interface web

A interface orienta o fluxo, reduz ações incompatíveis com o perfil exibido e oferece feedback. Ela não é usada como fonte de verdade para acesso: valores do navegador podem ser alterados e, por isso, não bastam para autorizar operações sensíveis.

### Fronteira server-side

Server Actions e APIs formam a camada que recebe as operações privilegiadas. Antes de cada ação relevante, a aplicação valida a identidade e confere se o papel e o tenant correspondem ao recurso solicitado.

### Persistência e regras

O registro central e as bases operacionais têm responsabilidades diferentes. Regras de acesso na camada de dados completam a defesa em profundidade; elas não dependem apenas do roteamento, de componentes ou de filtros aplicados na tela.

## Multi-tenancy: decisão e trade-off

| Escolha | Benefício | Custo assumido |
| --- | --- | --- |
| Contexto operacional isolado por cartório | Menor risco de mistura acidental de dados e fronteira mais clara para auditoria | Provisionamento, manutenção de regras e observabilidade exigem disciplina adicional. |
| Registro central para políticas e administração | Identidade e controles globais não precisam ser duplicados | Exige atenção constante para não concentrar dados operacionais indevidamente. |
| Autorização revalidada no servidor | Reduz confiança em entradas controladas pelo cliente | Mais contratos de autorização precisam ser mantidos e testados. |
| Compatibilidade durante a migração | Evita romper fluxos e dados de uso real | A evolução precisa tratar registros antigos como um requisito de arquitetura. |

## O que este documento não descreve

Não são publicados esquemas de coleções, nomes de recursos, rotas internas, políticas completas, procedimentos de provisionamento ou mecanismos de recuperação. Esses detalhes são úteis para a operação privada, mas não são necessários para explicar a decisão arquitetural.
