# Modelo de segurança

## Princípio de defesa em profundidade

O modelo trata segurança como um conjunto de camadas complementares. Nenhuma delas, isoladamente, é considerada suficiente para autorizar uma ação sensível.

| Camada | Papel | Não substitui |
| --- | --- | --- |
| Interface | Reduz caminhos confusos e comunica limites de acesso | Validação de identidade e autorização. |
| Autenticação | Confirma quem iniciou a sessão | Permissão para um recurso específico. |
| Autorização server-side | Confere identidade, papel, tenant e escopo em operações privilegiadas | Regras de persistência. |
| Regras de dados | Impõem limites próximos da persistência | Modelagem adequada do contexto e testes. |
| Auditoria mínima | Apoia rastreabilidade de operações administrativas | Observabilidade completa ou retenção de dados além do necessário. |

## Controles aplicados por cenário

### Acesso a dados de tenant

Uma operação precisa estar associada a um contexto autorizado. Para perfis com escopo local, o tenant da pessoa usuária precisa corresponder ao do recurso. Papéis globais possuem acesso ampliado somente dentro das permissões estabelecidas pelo produto.

### Administração e alteração de contexto

Administração não é definida apenas pelo que a tela mostra. A operação passa pela revalidação server-side. Essa mesma regra evita que um usuário contorne uma restrição alterando parâmetros no navegador.

### Exclusão de tenant

Por ser irreversível, a exclusão usa uma sequência de defesa: reautenticação recente, confirmação explícita, nova validação no servidor, bloqueio do contexto durante o processamento e registro mínimo do resultado. A plataforma também protege um ambiente histórico contra remoção acidental.

```mermaid
flowchart LR
    A["Solicitação explícita"] --> B["Reautenticação recente"]
    B --> C["Confirmação escrita"]
    C --> D["Revalidação server-side"]
    D --> E["Bloqueio controlado do contexto"]
    E --> F["Processamento em etapas"]
    F --> G["Recibo mínimo de auditoria"]
```

### Solicitação pública de contato

O fluxo de demonstração é tratado como entrada não confiável: valida conteúdo e origem, aplica controles contra automação e limita requisições. A mensagem segue para atendimento sem ser armazenada no banco de dados da aplicação. Se o provedor não confirmar a entrega, o fluxo falha de modo explícito.

### Privacidade e telemetria

Tecnologias de análise e medição são condicionadas ao consentimento. O material público não declara certificações, obrigações jurídicas ou conformidade formal além do que possa ser demonstrado por fonte verificável.

## Limites e não promessas

- Nenhum software é descrito aqui como invulnerável.
- Não há alegação de certificação, auditoria externa ou conformidade jurídica formal.
- O case study não divulga políticas completas, segredos, dados pessoais, logs ou procedimentos de resposta a incidentes.
- Relatos de segurança devem seguir a [política de segurança](../SECURITY.md), sem abrir issue pública com detalhes exploráveis.
