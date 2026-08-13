# Qualidade e entrega

## Estratégia de validação do produto

O produto privado mantém uma cancela local que combina testes automatizados, verificação de tipos e build de produção. Mudanças em isolamento, permissões, contato ou operações destrutivas devem receber testes de regressão proporcionais ao risco.

Os testes de isolamento se concentram em contratos de domínio, como contexto de tenant, filtragem de registros, hierarquia de papéis, eventos de auditoria e proteção contra ações irreversíveis em ambiente histórico.

## O que é evidência neste case study

| Tipo | Como é tratado |
| --- | --- |
| Decisões e fluxos | Documentados em alto nível, com os limites de publicação explícitos. |
| Estratégia de teste | Descrita pelos contratos que precisam ser protegidos, sem publicar dados ou código privado. |
| Resultado operacional | Limitado ao trecho automatizado e condicionado à revisão profissional. |
| Métricas, certificações e conformidade | Não são declaradas sem fonte pública verificável. |

## Qualidade desta documentação

O próprio repositório possui uma automação de documentação executada em pull requests e no branch principal. Ela verifica:

- links relativos entre os documentos Markdown;
- presença de um título principal por documento;
- ausência de padrões associados a segredos, identificadores de tenant ou endereços operacionais que não devem ser publicados.

Essa automação não substitui uma revisão humana. Ela é uma barreira objetiva contra erros repetitivos no material público.

## Processo de mudança

1. Consultar a fonte privada somente para confirmar fatos publicáveis.
2. Registrar a decisão e o limite de divulgação no case study.
3. Validar links e padrões proibidos localmente.
4. Abrir uma pull request com contexto, escopo e evidências de validação.
5. Integrar somente depois da validação remota e da revisão de conteúdo apropriada.

## Critério de atualização

O case study é atualizado quando uma mudança do produto altera uma decisão arquitetural, um controle de segurança publicável, uma tecnologia principal ou uma evidência operacional que possa ser comunicada honestamente. Ajustes internos de implementação não geram atualização automática.
