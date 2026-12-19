# Fundamentos de Segurança da Informação

## 1. O que é uma vulnerabilidade?

Uma vulnerabilidade é uma falha em um sistema, aplicação ou configuração que pode ser explorada e comprometer sua segurança.

Exemplos:
- Senhas fracas.
- Sistemas desatualizados.
- Falhas de validação de entrada.
- Consultas SQL construídas por concatenação de texto.

## 2. O que é uma ameaça?

Uma ameaça é qualquer situação ou agente que pode explorar uma vulnerabilidade e causar danos a um sistema ou aos seus dados.

Exemplos:
- Um invasor tentando acessar uma conta sem autorização.
- Um malware infectando um computador.
- Um funcionário utilizando indevidamente informações confidenciais.

## 3. O que é risco?

Risco é a possibilidade de uma ameaça explorar uma vulnerabilidade e causar algum impacto.

A análise de risco considera principalmente:
- Probabilidade de ocorrência.
- Impacto causado.
- Recursos e informações que podem ser afetados.

## 4. Tríade CIA

A tríade CIA representa três princípios fundamentais da segurança da informação.

### Confidencialidade
Garante que somente pessoas autorizadas tenham acesso às informações.

Exemplo: utilizar autenticação e controle de acesso para proteger dados de clientes.

### Integridade
Garante que as informações não sejam alteradas indevidamente.

Exemplo: impedir que um usuário sem autorização modifique registros de um banco de dados.

### Disponibilidade
Garante que sistemas e informações estejam acessíveis quando necessário.

Exemplo: manter backups e mecanismos de recuperação para evitar indisponibilidade dos serviços.

## 5. Boas práticas de segurança

- Utilizar senhas fortes e autenticação multifator.
- Manter sistemas e bibliotecas atualizados.
- Validar e tratar corretamente as entradas recebidas.
- Utilizar consultas parametrizadas para evitar SQL Injection.
- Aplicar o princípio do menor privilégio.
- Realizar backups periódicos.
- Monitorar registros e eventos de segurança.
- Utilizar criptografia para proteger informações sensíveis.
- Realizar testes somente em sistemas próprios ou com autorização explícita.

## 6. SQL Injection

SQL Injection é uma vulnerabilidade que ocorre quando dados fornecidos pelo usuário são incorporados de forma insegura a uma consulta SQL.

Uma das formas de prevenção é utilizar consultas parametrizadas, evitando concatenar diretamente entradas do usuário na instrução SQL.

Exemplo em Python com SQLite:

```python
cursor.execute(
    "SELECT * FROM usuarios WHERE email = ? AND senha = ?",
    (email, senha)
)
```

Dessa forma, os valores são tratados como parâmetros, e não como parte do comando SQL.

## 7. Mentalidade de segurança

A segurança deve ser considerada desde o desenvolvimento até a manutenção de um sistema.

O objetivo da análise de vulnerabilidades não é apenas encontrar falhas, mas compreender seus riscos, corrigir os problemas e evitar que aconteçam novamente.