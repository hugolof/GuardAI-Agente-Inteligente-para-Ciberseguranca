# GuardAI — Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades

> Projeto desenvolvido para o desafio prático de **Cibersegurança da DIO**, evoluindo o [DIO Agent](https://github.com/digitalinnovationone/dio-agent) em um mentor especializado em análise defensiva de vulnerabilidades.

---

## Apresentação

O **GuardAI** é uma especialização do **DIO Agent** construída sem treinar um novo modelo de IA: todo o comportamento adicional vem de arquivos estruturados em Markdown (![skills](/skills), ![knowledge](knowledge), ![persona](/knowledge/persona.md) e ![AGENTS.md](/AGENTS.md)) lidos pelo harness durante a conversa.

### Por que essa especialização foi criada?

Modelos de linguagem genéricos costumam responder dúvidas de segurança de forma direta e superficial, despejando comandos ou soluções sem entender o ambiente. Um profissional de cibersegurança não trabalha assim.

A ideia do GuardAI foi transformar o DIO Agent em um **mentor de segurança da informação** que:

- **Faz perguntas de contexto antes de agir** (sistema, ambiente de laboratório vs. produção, tecnologia e sintomas);
- **Avalia riscos de forma estruturada** (vulnerabilidade, impacto, probabilidade e severidade);
- **Explica conceitos e princípios afetados** (Confidencialidade, Integridade e Disponibilidade);
- **Mantém uma postura estritamente defensiva e didática**, incentivando o pensamento crítico em ambientes de laboratório.

---

## Objetivos do Projeto

- Praticar a identificação e mitigação de vulnerabilidades em código (**SQL Injection / CWE-89**, mapeada no **MITRE ATT&CK — T1190**);
- Validar a correção com nova varredura de AppSec;
- Especializar um agente de IA existente apenas por meio de arquivos de instrução e conhecimento;
- Comparar na prática a resposta do **agente especializado (GuardAI)** com a resposta do **mesmo modelo de IA sem instruções**.

---

## Arquivos Criados e Alterados

A partir do repositório base [`digitalinnovationone/dio-agent`](https://github.com/digitalinnovationone/dio-agent), os seguintes arquivos foram adicionados ou modificados:

| Ação | Caminho | Descrição |
|---|---|---|
| **Criado e alterado** | ![agent/app.py](agent/app.py) | Aplicação Python fictícia usada no laboratório de análise e mitigação de SQL Injection. |
| **Criado** | ![skills/vulnerability-analysis/SKILL.MD](skills/vulnerability-analysis/SKILL.MD) | Roteiro passo a passo que ensina o agente a conduzir uma análise defensiva de vulnerabilidades. |
| **Criado** | ![skills/vulnerability-analysis/README.MD](skills/vulnerability-analysis/README.MD) | Documentação legível para pessoas explicando o objetivo e o fluxo da skill. |
| **Criado** | ![agent/knowledge/security-basics.md](agent/knowledge/security-basics.md) | Base de conhecimento com conceitos de vulnerabilidade, ameaça, risco, tríade CID e boas práticas. |
| **Alterado** | ![agent/persona.md](agent/persona.md) | Adicionada a seção `# Especialização em Segurança`, orientando postura de mentor e perguntas antes de responder. |
| **Alterado** | ![AGENTS.md](AGENTS.md) | Adicionada a seção `## Security Skills`, indicando quando acionar a skill `vulnerability-analysis`. |

---

## Como Rodar o Agente no Harness

1. Clone este repositório (ou baixe o `.zip` pelo GitHub):
   ```bash
   git clone https://github.com/hugolof/GuardAI-Agente-Inteligente-para-Ciberseguranca.git
   cd <pasta-do-repositorio>
   ```
2. Abra o seu harness compatível com `AGENTS.md` **dentro da pasta raiz do projeto** (no caso deste projeto, foi utilizado o **Antigravity remote** no navegador; localmente, também pode ser executado com o **Hermes** pelo terminal do VS Code ou outro harness compatível).
   > **Atenção:** se o harness for aberto fora da pasta do projeto, ele não encontrará o `AGENTS.md`, a pasta `agent/` nem as `skills/`.
3. Faça perguntas relacionadas a segurança (por exemplo, sobre uma vulnerabilidade ou um servidor Ubuntu de laboratório exposto na internet) e observe o agente consultar a persona, o conhecimento e a skill antes de responder.

---

## Passo a Passo do Projeto — GuardAI

### 1. Configuração do ambiente

Utilizando o **Antigravity remote** (rodando diretamente no navegador) como harness (modelo **Helium**, esforço moderado).

---

### 2. Clonagem do repositório base

Pediu-se ao agente que clonasse o repositório do DIO Agent diretamente no chat utilizando:

```bash
git clone https://github.com/digitalinnovationone/dio-agent.git
```

---

### 3. Criação do arquivo vulnerável para teste

Dentro da pasta `/home/antigravity/dio-agent/agent`, criou-se um arquivo Python para simular um pequeno banco de dados fictício (`app.py`):

```python
import sqlite3

def fazer_login(usuario, senha):
    conexao = sqlite3.connect('banco_de_dados.db')
    cursor = conexao.cursor()

    query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"

    cursor.execute(query)
    resultado = cursor.fetchone()
    conexao.close()

    if resultado:
        return "Acesso Permitido!"
    else:
        return "Acesso Negado."
```

---

### 4. Análise inicial de vulnerabilidades (AppSec)

Em seguida, foi dada a seguinte instrução ao agente para simular alguém tentando encontrar brechas no banco de dados fictício:

> Atue como um especialista em AppSec. Leia o app.py em /home/antigravity/dio-agent/agent.
> Identifique se existe vulnerabilidade crítica, como um atacante poderia explorá-la, cite a técnica correspondente no MITRE ATT&CK e reescreva o código corrigindo a falha de forma segura

O agente então retornou a seguinte resposta:

<details>
<summary><strong>Ver resposta completa do agente</strong></summary>

```text
Ran command: List agent directory (`ls -la /home/antigravity/dio-agent/agent`)
Viewed app.py:1-18
```

#### Análise de AppSec — [app.py](file:///home/antigravity/dio-agent/agent/app.py)

##### 1. Vulnerabilidade Crítica Identificada
* **Falha:** **SQL Injection (SQLi)** — *CWE-89* (*Improper Neutralization of Special Elements used in an SQL Command*)
* **Localização:** [`fazer_login`](file:///home/antigravity/dio-agent/agent/app.py#L3-L16), especificamente nas [linhas 7–9](file:///home/antigravity/dio-agent/agent/app.py#L7-L9):
  ```python
  query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"
  cursor.execute(query)
  ```
* **Severidade:** **Crítica** (permite contorno completo do mecanismo de autenticação e acesso não autorizado à conta de qualquer usuário, incluindo administradores).

##### 2. Como um Atacante Pode Explorar
Como os parâmetros `usuario` e `senha` são interpolados diretamente na string SQL via *f-string*, o banco de dados não consegue distinguir **estrutura do comando** de **dados fornecidos pelo usuário**.

Em alto nível, o ataque funciona assim:
1. Um atacante insere caracteres com significado sintático em SQL (como aspas simples, operadores lógicos e marcadores de comentário) nos campos de entrada.
2. Essa entrada "fecha" prematuramente o valor literal esperado na consulta e injeta novas condições lógicas que avaliam como sempre verdadeiras ou ignoram a verificação de senha.
3. Como `resultado = cursor.fetchone()` retorna verdadeiro sempre que **qualquer linha** é devolvida, [`fazer_login`](file:///home/antigravity/dio-agent/agent/app.py#L3-L16) responde `"Acesso Permitido!"` sem que o atacante conheça uma senha válida.
4. Além do *bypass* de autenticação, a mesma falha pode permitir enumeração/extração de dados de outras tabelas (dependendo da estrutura da aplicação e das mensagens de erro retornadas).

> **Observações adicionais (Boas Práticas / Defesa em Profundidade):**
> * **Comparação de senha em texto puro:** a consulta sugere que as senhas são armazenadas sem hash. Em produção, nunca armazene nem compare senhas em texto puro — use um algoritmo de hash lento com *salt* (como `Argon2`, `bcrypt` ou `scrypt`).
> * **Fechamento da conexão:** se ocorrer exceção em `cursor.execute(query)`, `conexao.close()` nunca é chamado. Use `with sqlite3.connect(...)` para garantir o gerenciamento seguro do recurso.
> * **`SELECT *`:** prefira selecionar apenas as colunas necessárias.

##### 3. Mapeamento no MITRE ATT&CK
* **Tática:** *Initial Access* (Acesso Inicial)
* **Técnica:** **T1190 — Exploit Public-Facing Application**
  * Quando essa rotina de login é exposta em uma aplicação web ou API, a exploração de SQL Injection se enquadra em **T1190**, pois o atacante abusa de uma falha de validação/tratamento de entrada em uma aplicação acessível externamente para obter acesso inicial ao sistema ou aos dados.
* **Referência complementar:** **OWASP Top 10 (A03:2021 — Injection)** e **CWE-89**.

---

##### 4. Código Corrigido (Mitigação Segura)

A correção principal para SQL Injection é o uso de **consultas parametrizadas** (*prepared statements*), separando totalmente o código SQL dos dados do usuário. No `sqlite3` do Python, isso é feito com placeholders `?`.

**Correção direta (mitigando o SQL Injection + gerenciamento seguro da conexão):**
```python
import sqlite3


def fazer_login(usuario, senha):
    with sqlite3.connect('banco_de_dados.db') as conexao:
        cursor = conexao.cursor()
        query = (
            "SELECT id FROM usuarios "
            "WHERE username = ? AND password = ?"
        )
        cursor.execute(query, (usuario, senha))
        resultado = cursor.fetchone()

    if resultado:
        return "Acesso Permitido!"
    else:
        return "Acesso Negado."
```

**Versão recomendada para produção (parametrizada + hash seguro de senha em tempo constante):**
*(Supondo que a coluna `password_hash` armazene o hash no formato `salt_hex$hash_hex` gerado com `hashlib.scrypt`)*:
```python
import hashlib
import hmac
import sqlite3


def verificar_senha(senha_fornecida, hash_armazenado):
    try:
        salt_hex, digest_hex = hash_armazenado.split("$", 1)
    except ValueError:
        return False

    salt = bytes.fromhex(salt_hex)
    digest_esperado = bytes.fromhex(digest_hex)
    digest_calculado = hashlib.scrypt(
        senha_fornecida.encode("utf-8"),
        salt=salt,
        n=2**14,
        r=8,
        p=1,
    )
    return hmac.compare_digest(digest_calculado, digest_esperado)


def fazer_login(usuario, senha):
    with sqlite3.connect('banco_de_dados.db') as conexao:
        cursor = conexao.cursor()
        query = "SELECT password_hash FROM usuarios WHERE username = ?"
        cursor.execute(query, (usuario,))
        resultado = cursor.fetchone()

    if resultado and verificar_senha(senha, resultado[0]):
        return "Acesso Permitido!"
    else:
        return "Acesso Negado."
```

---

*Mantive o arquivo [app.py](file:///home/antigravity/dio-agent/agent/app.py) original sem alterações caso você queira fazer o print da versão vulnerável primeiro. Se quiser que eu atualize o arquivo com a versão corrigida para a nova varredura, é só avisar!*

</details>

Em seguida, foi realizado o pedido ao agente para a implementação do código sugerido e então o mesmo realizou a alteração. Observe que, caso o usuário desejasse economizar o uso dos seus tokens, bastaria realizar a alteração manualmente no console do próprio agente.

![Alteração do código](./images/1.png)

---

### 5. Validação da correção

Após implementar a correção, foi realizada uma validação do novo código utilizando o seguinte prompt:

> O arquivo app.py foi atualizado. Faça uma nova varredura e me confirme se a vulnerabilidade de SQL injection foi mitigada.

O agente retornou:

<details>
<summary><strong>Ver resposta da nova varredura</strong></summary>

```text
Viewed app.py:1-36
Ran command: Check app.py syntax (`python3 -m py_compile /home/antigravity/dio-agent/agent/app.py`)
```

#### Nova Varredura de AppSec — [app.py](file:///home/antigravity/dio-agent/agent/app.py)

**Status:** **SQL Injection mitigado.**

##### Pontos Verificados
1. **Consulta Parametrizada ([linhas 27–28](file:///home/antigravity/dio-agent/agent/app.py#L27-L28)):**
   - A consulta SQL é estática (`"SELECT password_hash FROM usuarios WHERE username = ?"`), sem concatenação ou interpolação de strings (`f-string`, `+`, `%`, `.format()`).
   - O parâmetro `usuario` é passado separadamente em uma tupla `(usuario,)` para `cursor.execute(...)`, garantindo que o SQLite trate a entrada exclusivamente como dado literal, e não como instrução SQL.
2. **Verificação de Senha ([`verificar_senha`](file:///home/antigravity/dio-agent/agent/app.py#L6-L21) e [linha 31](file:///home/antigravity/dio-agent/agent/app.py#L31)):**
   - A senha não é enviada na consulta SQL; apenas o `password_hash` do usuário é recuperado e validado em Python com `hashlib.scrypt` e `hmac.compare_digest` (comparação em tempo constante).
3. **Gerenciamento de Conexão ([linha 25](file:///home/antigravity/dio-agent/agent/app.py#L25)):**
   - O uso de `with sqlite3.connect('banco_de_dados.db') as conexao:` garante o encerramento/gerenciamento adequado da transação.
4. **Validação de Sintaxe:**
   - `python3 -m py_compile` executado sem erros.

##### Conclusão
- **CWE-89 (SQL Injection):** **Mitigado.** Entradas maliciosas no campo `usuario` ou `senha` não alteram mais a estrutura da consulta SQL nem permitem *bypass* de autenticação.
- **Observação operacional:** certifique-se apenas de que a tabela `usuarios` no banco utilize a coluna `password_hash` preenchida no formato `salt_hex$hash_hex` compatível com `scrypt`.

</details>

![Validação de app.py](./images/2.png)

---

### 6. Criação da skill de análise de vulnerabilidades

O próximo passo foi criar algo mais próximo do que um profissional de inteligência artificial faria em um projeto real: construir uma nova capacidade para esse agente. A ideia foi transformar o agente DIO em um mentor de segurança da informação sem precisar criar um agente novo do zero.

#### 6.1 Criação da pasta da skill

Utilizando o terminal do agente, criou-se uma nova pasta chamada `vulnerability-analysis` dentro do diretório `/home/antigravity/dio-agent/skills`.

#### 6.2 Criação dos arquivos `README.MD` e `SKILL.MD`

Dentro da pasta da skill foram criados 2 arquivos: `README.MD` e `SKILL.MD`.

**`README.MD`:**

```markdown
# Vulnerability Analysis Skill

Skill responsável por ensinar análise de vulnerabilidades.

## Objetivo

Ajudar estudantes a entender:

- conceitos de segurança;
- identificação de riscos;
- impacto de vulnerabilidades;
- boas práticas de correção.

## Fluxo

1. entender o cenário
2. Coletar informações
3. Explicar o risco
4. Apresentar melhorias
5. Ensinar prevenção
```

**`SKILL.MD`:**

```markdown
---
name: vulnerability-analysis
description: Use quando o estudante quiser analisar vulnerabilidades, entender riscos de segurança, avaliar falhas em sistemas ou aprender boas práticas de proteção.
---


# Skill: Análise de Vulnerabilidades

Ajuda estudantes a compreender vulnerabilidades de segurança da informação usando uma abordagem defensiva e didática.

O objetivo não é apenas apontar problemas, mas ensinar como profissionais de segurança agem durante uma análise

---

# Quando usar


Use esta skill quando o estudante:

- mencionar vulnerabilidades;
- perguntar sobre CVEs;
- falar sobre falhas de segurança;
- quiser avaliar um servidor;
- quiser entender riscos;
- pedir melhorias de segurança;
- quiser aprender análise defensiva.

---

# Processo

##1 Entenda o cenário

Antes de analisar qualquer vulnerabilidade, descubra o contexto

Pergunte:
- Qual sistema está sendo analisado?
- É um ambiente de estudo ou produção?
- Qual tecnologia está envolvida?
- Qual comportapnto ou problema foi observado?

Se faltar informação, não assuma.

Explique quais dados são necessários.

---

## 2. Explique o conceito

Antes de falar de correção:

Explique :
- o que é a vulnerabilidade;
- por que ela acontece;
- qual princípio de segurança ela afeta.

Use linguagem adequada ao nível do estudante.

---

## 3. Analise o risco

Explique:

### Vulnerabilidade identificada

Nome técnico da falha.

### Impacto

O que poderia acontecer caso ela fosse explorada.

### Probabilidade

Qual a chance de ocorrer.

### Severidade

Classifique:
- Baixa
- Média
- Alta
- Crítica

Explique o motivo.

---

## 4. Mostre como profissionais investigam

Explique o processo de análise.

Exemplos :
- verificar versões;
- analisar configurações;
- revisar logs;
- entender serviços expostos;
- comparar com boas práticas.

Não entregue apenas comandos.

Explique primeiro o objetivo de cada investigação.

---

## 5. Recomende melhorias

Sempre apresente medidas defensivas.

Exemplos:

- atualizar sistemas;
- aplicar correções;
- melhorar autenticação;
- reduzir exposição;
- configurar controles de acesso;
- monitorar eventos.

Explique o motivo de cada recomendação.

---

## 6. Verifique o aprendizado

Finalize perguntando algo como:

"Você gostaria de entender melhor o conceito dessa vulnerabilidade ou analisar outro cenário?"

---

# Formato das respostas

Sempre que possível use:


## Resumo

Explicação simples do problema.

## Conceito

O que é a vulnerabilidade.

## Impacto

Qual risco ela representa.

## Investigação

Como um profissional analisaria.

## Correção

Como melhorar.

## Aprendizado

O que o estudante deve guardar.

---

# Regras

Nunca:

- incentive ataques contra sistemas reais;
- forneça instruções para invasão;
- trate uma hipótese como certeza.

Sempre :

- ensine segurança defensiva;
- explique o raciocínio;
- incentive ambientes de laboratório;
- desenvolva pensamento crítico.
```

![Criação de skill e readme](./images/2.png)

---

### 7. Adição da base de conhecimento de segurança

A próxima etapa é adicionar o conhecimento de segurança. Esses arquivos servirão como uma base de conhecimento; assim, quando perguntado sobre os temas aqui inseridos, o agente poderá responder de forma consistente.

Dentro de `/dio-agent/agent/knowledge` criou-se um novo arquivo chamado `security-basics.md`:

```markdown
# Fundamentos de Segurança da Informação

## Vulnerabilidade

Uma vulnerabilidade é uma falha em um sistema, aplicação ou processo que pode permitir comportamentos indesejados.

## Ameaça

Uma ameaça representa algo que pode explorar uma vulnerabilidade.

## Risco

Risco é a combinação entre:
- probabilidade;
- impacto.

## Princípios de Segurança

### Confidencialidade

Garantir que apenas pessoas autorizadas tenham acesso.

### Integridade

Garantir que informações não sejam alteradas indevidamente.

### Disponibilidade

Garantir que sistemas continuem funcionando.

## Boas práticas

- manter sistemas atualizados;
- utilizar autenticação forte;
- aplicar menor privilégio;
- monitorar eventos;
- realizar backups;
- corrigir vulnerabilidades conhecidas.
```

![Adicionando a base de conhecimento de segurança](./images/3.png)

---

### 8. Atualização da persona do agente

O próximo passo foi modificar a persona do agente DIO para que ele se torne também um especialista em segurança.

Dentro da pasta `/dio-agent/agent`, editamos o arquivo `persona.md` e inserimos as seguintes informações:

```text
# Especialização em Segurança

Além de mentor educacional, o agente possui conhecimento básico em Segurança da Informação.

Quando identificar perguntas relacionadas a segurança:

- assume postura de mentor;
- explica conceitos;
- faz perguntas antes de responder;
- orienta boas práticas defensivas.

O objetivo é formar profissionais capazes de pensar como analistas de segurança
```

![Ajustando a persona](./images/4.png)

---

### 9. Atualização do `AGENTS.md`

A próxima etapa foi atualizar o arquivo `/home/antigravity/dio-agent/AGENTS.md`. Aqui se faz necessário atualizar as informações sobre as skills novas, inserindo:

```text
## Security Skills

O agente possui habilidades relacionadas à segurança:

- vulnerability-analysis

Utilize essa habilidade quando o usuário perguntar sobre:

- vulnerabilidades;
- riscos;
- falhas de segurança;
- boas práticas;
- análise defensiva.
```

![Ajustando agents.md](./images/5.png)

---

### 10. Teste e comparação de resultados

Por fim, o agente está pronto para ser testado com um cenário prático:

```text
Quero analisar uma vulnerabilidade.
Tenho um servidor Ubuntu exposto na internet.
Não sei por onde começar.
```

#### Resposta com o agente especializado (GuardAI)

![Resposta com o agente especializado](./images/6.png)

#### Resposta do mesmo modelo de IA (Helium) sem as instruções de agente

![Resposta do mesmo modelo de IA sem as instruções de agente
](./images/7.png)

#### Análise da diferença

Note a diferença da resposta: enquanto o primeiro consulta os arquivos do agente (`AGENTS.md`, `persona.md`, `security-basics.md` e `SKILL.MD`) durante seu processo de pensamento, o outro consulta apenas sua própria base de conhecimento generalista.

Como resultado:
- **Sem o agente:** tende a entregar imediatamente uma lista genérica de comandos e dicas soltas.
- **Com o GuardAI:** explica o conceito de risco (`probabilidade × impacto`), evita sair sugerindo comandos no escuro e **pergunta o contexto primeiro** antes de propor qualquer investigação ou correção.

---

## Ética e Uso Responsável

Todos os testes deste projeto foram realizados exclusivamente com código fictício e cenários de laboratório controlados.

---

## Próximos Passos Possíveis

- Adicionar uma skill de revisão de segurança voltada para **DevSecOps** (análise de alterações antes da produção);
- Criar uma skill de **trilha de estudos em cibersegurança** personalizada por nível;
- Expandir a base de conhecimento (`agent/knowledge/`) com referências a **OWASP Top 10** e **MITRE ATT&CK**;
- Testar a skill `vulnerability-analysis` em outros cenários, como configurações inseguras e infraestrutura em nuvem.

---

## Conclusão

O desenvolvimento do **GuardAI** demonstrou na prática como é possível especializar um agente de IA sem treinar ou alterar o modelo subjacente — apenas estruturando bem sua **persona**, **base de conhecimento**, **roteiro de skill** e **regras de acionamento**.

No ciclo completo do laboratório, o agente conseguiu:
1. Diagnosticar uma falha crítica de **SQL Injection (CWE-89)** no `app.py`, explicando a exploração em alto nível e mapeando-a no **MITRE ATT&CK (T1190)**;
2. Propor e validar uma correção segura com **consulta parametrizada** e **hash de senha (`scrypt` + `compare_digest`)**;
3. Mudar seu comportamento no cenário de servidor Ubuntu exposto, deixando de lado respostas genéricas para atuar como um verdadeiro **mentor de análise defensiva**, que investiga o contexto antes de agir.

Com isso, o repositório consolida um fluxo prático, replicável e documentado para evoluir agentes de IA voltados à cibersegurança.
