# Revisão estática de SQL Injection

Em um desenho de login inseguro, o nome informado pelo usuário é incorporado ao texto da instrução SQL antes de o driver interpretá-la. O ponto de falha está na passagem da entrada ao construtor da consulta. Essa mistura pode alterar a interpretação da instrução e comprometer a decisão de autenticação. A classe de fraqueza é [CWE-89](https://cwe.mitre.org/data/definitions/89.html).

Em uma aplicação exposta à internet, a mesma fraqueza pode fazer parte de um cenário de obtenção de acesso inicial. Esse comportamento pode ser mapeado a [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/). Para estimar o risco de um caso concreto, confirme exposição, alcance da consulta, permissões do banco e sensibilidade dos dados.

No [app.py](../app.py), a função `autenticar` mantém o texto SQL fixo. O nome do usuário chega ao SQLite no segundo argumento de `execute`, que vincula o valor ao marcador `?`. A senha é verificada depois da consulta, usando o resumo derivado e o sal do registro. O exemplo abre um SQLite em memória, usa uma conta fictícia e roda pelo terminal.

## O que verificar

- A consulta recebe a entrada como parâmetro e o cadastro de exemplo usa a mesma separação entre instrução e valores.
- O nome fictício `d'ávila` é localizado com a senha correta. O apóstrofo faz parte do nome.
- Uma senha incorreta e um usuário inexistente recebem a mesma mensagem de recusa.
- A conclusão fica restrita ao fluxo analisado, com as evidências de revisão e de execução registradas separadamente.

[Documentação do Python sobre parâmetros em consultas SQLite](https://docs.python.org/3/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries)
