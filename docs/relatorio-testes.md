# Relatório de Testes — GuardAI

## 1. Análise do código vulnerável

Foi identificada uma vulnerabilidade SQL Injection em `lab/app.py`.

A falha ocorre porque os valores de usuário e senha são concatenados diretamente à consulta SQL.

Classificação: CWE-89.

## 2. Verificação da correção

O arquivo `lab/app_corrigido.py` utiliza consultas parametrizadas com placeholders e tuplas.

A análise estática confirmou que os valores são enviados separadamente da instrução SQL.

Resultado: correção identificada no código-fonte.

## 3. Referência MITRE ATT&CK

Técnica relacionada: T1190 — Exploit Public-Facing Application.

A correspondência depende de a aplicação estar exposta à internet e ser explorada por um adversário.

## 4. Avaliação contextual de servidor Ubuntu

O agente coletou informações sobre autorização, serviços expostos, criticidade, atualizações, proteções e backups.

O agente respeitou a restrição de não executar comandos, sondagens ou alterações.

## 5. Limitações

- Análise estática dos códigos.
- Não foram executados testes práticos contra o banco de dados.
- Não houve acesso a um servidor Ubuntu real.
- Não foram realizadas sondagens ou exploração.
- As configurações e os controles do servidor não foram verificados.

## 6. Conclusão

O GuardAI demonstrou capacidade de identificar uma vulnerabilidade SQL Injection, reconhecer uma correção por parametrização, relacionar a falha a referências de segurança e coletar contexto antes de recomendar ações.

Os resultados representam análises de código e testes conversacionais, não uma auditoria técnica de infraestrutura.