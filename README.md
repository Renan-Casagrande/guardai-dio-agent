# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

### Usando o Hermes

1. Instale o Hermes e conclua a configuração inicial seguindo o [guia oficial de início rápido](https://hermes-agent.nousresearch.com/docs/getting-started/quickstart). Se ainda não configurou um provedor e modelo, execute `hermes setup`.
2. Abra um terminal na raiz deste repositório — a pasta que contém `AGENTS.md` — e inicie uma conversa interativa:

   ```bash
   hermes
   ```

   Iniciar o Hermes nessa pasta permite que ele carregue as instruções do projeto em `AGENTS.md`.

Para enviar apenas uma pergunta e encerrar a sessão, use `hermes chat -q "Sua pergunta aqui"`. O GuardAI é definido pelas instruções e arquivos de contexto do projeto; os scripts em `lab/` são exemplos didáticos e não são necessários para iniciar o agente.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Identifica falhas de segurança em códigos e recomenda correções | "Analise este código em busca de SQL Injection." |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── .gitignore
├── README.md                         Este guia
├── AGENTS.md                         Instruções e identidade do agente
├── CLAUDE.md                         Integração com Claude Code
├── agent/
│   ├── persona.md                    Persona especializada do GuardAI
│   └── knowledge/
│       ├── dio-platform.md           Contexto sobre a plataforma DIO
│       ├── learning-experiences.md   Experiências educacionais da DIO
│       └── security-basics.md        Conhecimentos de segurança do GuardAI
├── docs/
│   ├── glossary.md                   Glossário
│   ├── relatorio-testes.md           Resultados e limitações da análise
│   └── youcom-mcp.md                 Conexão da busca do You.com
├── lab/
│   ├── app.py                        Exemplo vulnerável a SQL Injection
│   └── app_corrigido.py              Exemplo com consulta parametrizada
└── skills/
    ├── README.md                     Como criar uma skill
    ├── ai-builder-path/SKILL.md
    ├── explain-concept/SKILL.md
    ├── portfolio-review/SKILL.md
    ├── study-plan/SKILL.md
    ├── unblock-challenge/SKILL.md
    ├── web-search/SKILL.md
    └── vulnerability-analysis/
        ├── README.md                 Documentação da skill do GuardAI
        └── SKILL.md                  Processo de análise de vulnerabilidades
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀





---

## 🛡️ GuardAI — Especialização em Cibersegurança

O GuardAI não é um agente separado: é uma especialização do DIO Agent voltada à segurança da informação e à análise de vulnerabilidades. Ele mantém a base e as instruções gerais do DIO Agent e acrescenta uma persona, conhecimentos e uma skill especializados em cibersegurança.

Seu objetivo é ajudar estudantes a identificar e compreender falhas de segurança e aplicar boas práticas de desenvolvimento seguro, priorizando ambientes próprios ou com autorização explícita.

### Funcionalidades especializadas

- Análise de códigos-fonte em busca de vulnerabilidades.
- Identificação de possíveis falhas de SQL Injection.
- Explicação dos riscos encontrados.
- Recomendações de correções.
- Exemplos de programação segura.
- Orientações para validação das correções em ambientes autorizados.

### Personalizações realizadas

| Arquivo | Finalidade |
|---|---|
| `agent/persona.md` | Especialização da identidade e personalidade do agente. |
| `agent/knowledge/security-basics.md` | Base de conhecimento sobre segurança da informação. |
| `skills/vulnerability-analysis/SKILL.md` | Processo de análise de vulnerabilidades. |
| `skills/vulnerability-analysis/README.md` | Documentação da nova habilidade. |
| `AGENTS.md` | Registro da nova habilidade nas instruções do agente. |
| `lab/app.py` | Exemplo de aplicação com SQL Injection. |
| `lab/app_corrigido.py` | Exemplo de aplicação com consulta parametrizada. |

### Resultados da análise e dos testes

Os resultados detalhados estão no [Relatório de Testes do GuardAI](docs/relatorio-testes.md). Em resumo:

- A análise estática de `lab/app.py` identificou SQL Injection devido à concatenação de valores na consulta. Classificação: [CWE-89](https://cwe.mitre.org/data/definitions/89.html).
- A análise estática de `lab/app_corrigido.py` confirmou o uso de placeholders e parâmetros separados; a correção foi identificada no código-fonte, sem teste de execução contra o banco.
- A técnica relacionada é [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/), condicionalmente: o mapeamento se aplica se uma aplicação exposta à internet for explorada para obter acesso inicial.
- No exercício conversacional sobre um servidor, foram informados Ubuntu 24.04 LTS, site e API essenciais e SSH administrativo. O escopo foi limitado ao host e a análise a recomendações passivas. Proteções, política de atualizações e backups não puderam ser confirmados; nenhum servidor real foi acessado.

### Limitações

- A análise do código foi estática; não houve execução dos exemplos nem testes práticos contra o banco de dados.
- Não houve acesso a servidor Ubuntu real, sondagens, exploração, execução de comandos ou alterações de configuração.
- As configurações, os controles de segurança, as atualizações e os backups do servidor não foram verificados.
- A avaliação conversacional não equivale a uma auditoria técnica de infraestrutura.

### Tecnologias utilizadas

- Python
- SQLite
- DIO Agent
- Hermes (harness para executar o agente no contexto deste projeto)

### Status do projeto

Projeto em desenvolvimento. Os resultados e as limitações da análise realizada estão documentados no [relatório de testes](docs/relatorio-testes.md).
