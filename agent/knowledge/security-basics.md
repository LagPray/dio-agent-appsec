# Fundamentos de segurança

## Vulnerabilidade, ameaça e risco

- **Vulnerabilidade** é uma fraqueza em código, configuração ou processo que pode comprometer um ativo.
- **Ameaça** é uma circunstância ou evento que pode causar dano, como o acesso indevido a um serviço.
- **Risco** combina a possibilidade de um evento com a consequência no contexto do ativo. Exposição, dados e controles podem mudar a avaliação da mesma fraqueza.

## Confidencialidade, integridade e disponibilidade

- **Confidencialidade** preserva o acesso às informações pelas pessoas autorizadas.
- **Integridade** protege dados, decisões e configurações contra alterações indevidas.
- **Disponibilidade** mantém sistemas e dados acessíveis quando necessários.

## Como estimar severidade

**Impacto baixo** indica efeito pequeno e localizado. **Médio** indica perda relevante e contida. **Alto** indica consequência grave, como exposição de dados sensíveis, quebra importante de um controle de acesso ou interrupção de um serviço crítico. Use a consequência mais relevante que o cenário sustentar.

**Probabilidade baixa** indica exposição limitada ou pré-requisitos difíceis. **Média** indica que parte das condições está presente e há barreiras relevantes. **Alta** indica caminho acessível no contexto, poucos pré-requisitos e ausência de controles eficazes conhecidos.

| Impacto / probabilidade | Baixa | Média | Alta |
| --- | --- | --- | --- |
| Baixo | Baixa | Baixa | Média |
| Médio | Baixa | Média | Alta |
| Alto | Média | Alta | Crítica |

Esta é uma matriz qualitativa do projeto. Se impacto ou probabilidade estiverem indeterminados por falta de evidência, registre severidade indeterminada e a informação necessária para reavaliar.

## Boas práticas

- Vincule valores como parâmetros em consultas SQL. Mantenha a instrução fixa e deixe o driver interpretar a entrada como dado.
- Aplique privilégio mínimo às contas de serviços e limite a exposição de interfaces administrativas.
- Mantenha dependências e sistemas atualizados e registre eventos relevantes sem gravar senhas, tokens ou outros segredos.
- Revise a mudança no ponto em que o dado entra na operação sensível. Em ambiente local, confirme o funcionamento normal e os casos de recusa com dados fictícios.

## Referências para classificação

[CWE-89](https://cwe.mitre.org/data/definitions/89.html) descreve a classe de fraqueza SQL Injection. [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/) descreve o uso de uma fraqueza em aplicação exposta para obter acesso inicial. O mapeamento depende desse cenário de exposição e acesso inicial.
