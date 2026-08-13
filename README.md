# Atlas Notarial — Case Study Técnico

> Arquitetura multi-tenant, fronteiras de segurança e decisões de engenharia para uma plataforma de operações cartoriais.

[Produto](https://atlasnotarial.com.br) · [Limites de publicação](#limites-de-publicação) · [Segurança](./SECURITY.md)

## Navegação

| Documento | Leitura |
| --- | --- |
| [Arquitetura](./docs/architecture.md) | Contextos de dados, fluxos de autorização e trade-offs do multi-tenancy. |
| [Modelo de segurança](./docs/security-model.md) | Responsabilidades por camada, defesa em profundidade e operações sensíveis. |
| [Decisões de engenharia](./docs/decisions.md) | Registro conciso das decisões que orientam a evolução do produto. |
| [Qualidade e entrega](./docs/quality-and-delivery.md) | Estratégia de validação, limites de evidência e automação deste repositório. |

## Visão geral

O Atlas Notarial concentra ferramentas operacionais, comunicação interna e administração em um único ambiente para cartórios. O objetivo é substituir documentos dispersos, consultas repetitivas e conferências manuais por fluxos digitais organizados, preservando a revisão profissional onde ela continua necessária.

Este repositório é um case study público. Ele descreve decisões e critérios técnicos do produto, mas não disponibiliza o código-fonte, credenciais, configurações de infraestrutura, dados de clientes ou detalhes que ampliem a superfície de ataque.

## O problema

Uma operação cartorial reúne rotinas que precisam de padronização, rastreabilidade e contexto: consulta e formatação de dados, geração de documentos recorrentes, organização de acervo, comunicação da equipe e administração de acessos.

O desafio não era apenas reunir ferramentas. Era permitir que cada cartório tivesse seu próprio contexto operacional sem transformar o front-end em uma autoridade de segurança ou misturar dados entre tenants.

## Objetivos de engenharia

- Isolar contexto, dados e permissões por cartório desde a modelagem de acesso.
- Centralizar a identidade e as políticas globais sem centralizar indevidamente os dados operacionais.
- Tratar o servidor como a fronteira de autorização para operações privilegiadas.
- Manter rastreabilidade mínima para operações administrativas sensíveis.
- Preservar compatibilidade com dados e usuários existentes durante a evolução para multi-tenancy.
- Validar mudanças de isolamento, permissões e exclusão de tenant com testes de regressão.

## Arquitetura em alto nível

```mermaid
flowchart LR
    U["Usuário autenticado"] --> W["Aplicação web\nNext.js + TypeScript"]
    W --> A["Firebase Authentication"]
    W --> B["Fronteira server-side\nServer Actions e APIs"]
    B --> G["Validação de token\npapel, tenant e escopo"]
    G --> C["Registro central\nperfis, tenants, configuração e auditoria"]
    G --> T["Base operacional isolada\npor cartório"]
    C --> P["Políticas e regras de acesso"]
    T --> P
```

| Camada | Responsabilidade | Decisão de segurança |
| --- | --- | --- |
| Aplicação web | Interface, fluxos de trabalho e feedback ao usuário | O estado do cliente melhora a experiência, mas não concede acesso. |
| Autenticação | Identidade da pessoa usuária | Operações sensíveis validam o token no lado do servidor. |
| Fronteira server-side | Operações privilegiadas e integrações | Verifica papel, tenant e escopo antes de executar a ação. |
| Registro central | Perfis, cadastro de tenants, configuração e auditoria | Mantém as políticas globais separadas dos dados operacionais. |
| Base operacional por tenant | Dados e índices da rotina de cada cartório | Reduz risco de mistura acidental de contexto entre cartórios. |

## Decisões que orientaram o produto

### 1. Multi-tenancy é uma regra de domínio, não um filtro visual

Cada operação considera o tenant ativo. O desenho usa um registro central para identidade, configuração e auditoria, enquanto as rotinas operacionais vivem em bases isoladas por cartório. A separação também é aplicada nas decisões de persistência e autorização.

**Trade-off:** o provisionamento e a manutenção de regras ficam mais exigentes, porque a entrada de um novo tenant precisa criar e validar seu ambiente. Em troca, a fronteira de dados fica explícita e auditável.

### 2. A interface não é a autoridade

Controles de tela evitam caminhos confusos, mas não substituem autorização. Ações privilegiadas passam por uma fronteira server-side que valida a identidade, o papel, o tenant e o escopo aplicável antes de acessar recursos administrativos ou operacionais.

Esse desenho evita confiar em valores controláveis pelo navegador, como estado de sessão exibido na interface ou parâmetros de rota.

### 3. Papéis preservam responsabilidade e escopo

O modelo de acesso diferencia administração global, suporte operacional entre tenants, gestão do próprio cartório, uso cotidiano e estado bloqueado. A hierarquia é mantida como uma regra única de domínio, em vez de distribuir verificações diferentes por telas e componentes.

### 4. Operações destrutivas exigem intenção verificável

Fluxos como exclusão de tenant recebem controles adicionais: reautenticação recente, confirmação escrita, bloqueio do ambiente durante o processo e recibo mínimo de auditoria. Um tenant histórico recebe proteção contra exclusão acidental.

### 5. Privacidade começa no fluxo público

O formulário de contato usa validação server-side, verificação de origem, honeypot, tempo mínimo de preenchimento e limitação de requisições. A mensagem é enviada ao canal de atendimento sem persistência no banco da aplicação; falhas do provedor não são apresentadas como sucesso.

## Qualidade e evidências

O projeto privado mantém uma cancela de validação com testes automatizados, verificação de tipos e build de produção. Os testes de isolamento cobrem, entre outros pontos:

- derivação e validação do contexto de tenant;
- filtragem de registros pelo tenant selecionado;
- hierarquia de papéis;
- estrutura de eventos de auditoria;
- restrições para recursos específicos de um tenant;
- proteção contra exclusão de ambiente histórico.

O resultado operacional mais direto aparece em um fluxo de formatação de dados: campos automatizados deixam de ser transcritos manualmente e chegam organizados para revisão. A automação não elimina a conferência profissional do documento final.

Detalhes sobre o modelo de validação e a diferença entre evidência técnica e alegação mensurável estão em [Qualidade e entrega](./docs/quality-and-delivery.md).

## Stack

| Área | Tecnologias |
| --- | --- |
| Aplicação | Next.js, App Router, React e TypeScript |
| Interface | Tailwind CSS, shadcn/ui e Lucide |
| Dados e identidade | Firebase Authentication e Firestore |
| Qualidade | Vitest, TypeScript e build de produção |
| Experiência | Framer Motion, GSAP e suporte a `prefers-reduced-motion` |

## Limites de publicação

Para manter este case study útil sem expor o produto, este repositório não inclui:

- código-fonte ou regras completas de autorização;
- identificadores de tenants, estrutura detalhada das coleções, rotas internas ou configurações de deploy;
- credenciais, chaves, tokens, logs ou dados de clientes;
- procedimentos operacionais de exclusão, recuperação ou resposta a incidentes;
- métricas comerciais, declarações de certificação ou promessas de conformidade sem evidência pública verificável.

Relatos de vulnerabilidade devem seguir as orientações em [SECURITY.md](./SECURITY.md).

## Aprendizados

1. Em sistemas multi-tenant, isolamento precisa aparecer no modelo de dados, na autorização e nos testes — não apenas na navegação.
2. A manutenção de compatibilidade deve ser tratada como requisito de arquitetura quando a aplicação evolui com dados reais.
3. Operações administrativas são produtos por si só: precisam de confirmação, observabilidade e limites claros.
4. Transparência pública é mais confiável quando documenta decisões e restrições sem expor detalhes que deveriam continuar privados.

---

Desenvolvido por [Kauê Ruon](https://github.com/Kauerc10). Este material descreve uma visão técnica pública do Atlas Notarial e não substitui documentação operacional, jurídica ou de segurança do produto.
