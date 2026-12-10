# Departamento de Reclamações Inúteis

CRUD acadêmico desenvolvido com Python, JSON, HTML, CSS e JavaScript.

## Sobre o projeto

Projeto desenvolvido por alunos do **Instituto de Tecnologia do Piauí – PIT**, para a disciplina de **Lógica, Algoritmos e Programação**, sob orientação da professora **Evelyn Karinne Silva**.

**Equipe:**

- Victor Gabriel Soares
- Ruan Barroso
- Renan Guilherme Rodrigues

## Tema escolhido

Escolhemos o tema **Departamento de Reclamações Inúteis**: um sistema de terminal, com um toque de humor, onde o usuário registra uma reclamação com seu nome e o texto da queixa, lista todas, altera o texto de uma reclamação existente e exclui reclamações. Apesar do tom divertido, o sistema é um CRUD completo, que usa lista de dicionários, funções e arquivo JSON para que os dados não se percam quando o programa fecha. Também desenvolvemos uma página HTML para visualizar e editar os mesmos dados.

## Dificuldades enfrentadas

A principal dificuldade do grupo foi compreender o funcionamento de um CRUD em Python, desde os conceitos mais simples até as operações de manipulação dos dados. Os pontos que exigiram mais estudo foram:

- a inserção de novos dados e a geração de identificadores que não se repetem;
- a gravação e a sobrescrita do arquivo JSON, entendendo que, a cada operação, a lista inteira é regravada no arquivo;
- a atualização e a exclusão de itens a partir do identificador;
- a organização de todas as reclamações em uma única lista de dicionários;
- a compreensão do funcionamento do código como um todo, função por função.

Para superá-las, o grupo estudou cada função do código separadamente e testou as operações no terminal e no arquivo JSON.

## Uso de IA

**IA utilizada:** Claude (Anthropic).

**No que ajudou:**

- gerou o código inicial do CRUD em Python e da página HTML;
- ajudou a montar este README;
- explicou o funcionamento de cada função e das estruturas de dados usadas;
- revisou o código e apontou pontos de melhoria (listados em "Limitações conhecidas");

**O que o grupo fez:** Estudamos cada função do código separadamente até conseguir explicá-la com as nossas palavras, testamos as quatro operações no terminal conferindo o resultado no reclamacoes.json, e testamos entradas inválidas, como letra no lugar do ID, campos vazios e ID inexistente.

## Como executar

1. Tenha o Python 3 instalado.
2. Coloque `reclamacoes_com_os.py` e `reclamacoes.html` na mesma pasta.
3. Abra o terminal nessa pasta e execute:

   ```bash
   python reclamacoes_com_os.py
   ```

4. Use o menu: `1-Criar  2-Listar  3-Atualizar  4-Excluir  0-Sair`.
5. Para ver a versão visual, dê dois cliques em `reclamacoes.html`, clique em **Abrir reclamacoes.json** e escolha o arquivo da pasta.

O arquivo `reclamacoes.json` é criado automaticamente na primeira vez que uma reclamação é cadastrada. Não há servidor: o HTML abre direto no navegador.

## Estrutura dos arquivos

- `reclamacoes_com_os.py`: CRUD no terminal, com leitura e gravação do JSON.
- `reclamacoes.html`: interface visual (estilos e JavaScript no mesmo arquivo) que abre o JSON e permite criar, listar, atualizar e excluir.
- `README.md`: este documento.
- `reclamacoes.json`: arquivo de dados, criado automaticamente pelo Python (não conta como arquivo de código).

## Formato do JSON

O arquivo armazena uma lista de reclamações. Cada reclamação tem três campos:

```json
[
    {
        "id": 1,
        "nome": "Carlos",
        "queixa": "O sinal ta vermelho toda hora que eu chego"
    }
]
```

O novo `id` é sempre o maior `id` existente mais 1. Por isso, ao excluir a reclamação com o maior `id`, esse número pode ser usado de novo.

## Operações do CRUD

| Operação | Opção no terminal | Função Python | O que faz |
|---|---|---|---|
| Create | `1-Criar` | `criar()` | Pede nome e reclamação, gera o novo `id`, adiciona na lista e salva |
| Read | `2-Listar` | `listar()` | Mostra `id`, `nome` e `queixa` de cada reclamação |
| Update | `3-Atualizar` | `atualizar()` | Busca pelo `id` e troca apenas o campo `queixa` |
| Delete | `4-Excluir` | `excluir()` | Busca pelo `id`, pede confirmação (`s/n`) e remove o item |

A função `buscar()` é usada por Atualizar e Excluir para encontrar a reclamação pelo `id`. As funções `carregar()` e `salvar()` fazem a leitura e a gravação do JSON.

## Como o código funciona, passo a passo

### Fluxo geral

1. Ao iniciar, a função `main` chama `carregar()`, que lê o `reclamacoes.json` e o transforma em uma **lista na memória** (cada item é um dicionário com `id`, `nome` e `queixa`).
2. O usuário escolhe uma opção do menu, e a função correspondente recebe essa lista (`dados`).
3. A função altera a lista: adiciona, troca um campo ou remove um item.
4. Em seguida, chama `salvar(dados)`, que regrava o arquivo com a lista atual.

Assim, depois de cada operação bem-sucedida, a lista na memória e o arquivo ficam iguais. Apenas o `listar` não altera nada e, por isso, não salva.

### Funções de apoio

**Caminho do arquivo.** As variáveis `PASTA` e `ARQUIVO` usam `os.path` para montar o caminho do JSON na mesma pasta do `.py`, não importa de onde o terminal tenha sido aberto.

**`carregar()`** abre o arquivo e usa `json.load` para ler a lista. Há três situações:

- o arquivo não existe: devolve uma lista vazia (é o que acontece na primeira execução);
- o arquivo existe e está correto: devolve a lista lida;
- o arquivo está corrompido (`json.JSONDecodeError`): o programa avisa e encerra, para não sobrescrever dados que ainda podem ser recuperados.

**`salvar(dados)`** não grava direto no arquivo principal. Ela segue três passos:

```python
temporario = ARQUIVO + ".tmp"                       # 1. define um arquivo temporário
json.dump(dados, f, ensure_ascii=False, indent=4)   # 2. grava a lista inteira nele
os.replace(temporario, ARQUIVO)                     # 3. troca o temporário pelo verdadeiro
```

Se algo falhar no passo 2, o arquivo verdadeiro continua intacto. O `ensure_ascii=False` mantém os acentos e o `indent=4` deixa o JSON legível.

**`ler_texto(mensagem)`** repete a pergunta dentro de um `while True` até o usuário digitar algo. O `.strip()` remove espaços nas pontas, então um texto só com espaços também é recusado. Por isso nenhuma reclamação fica em branco.

**`buscar(dados)`** pede um ID e o converte com `int()`. Se o usuário digitar letras, o `try/except ValueError` captura o erro e avisa. Depois, percorre a lista comparando o `id` de cada item. Se achar, devolve o item; se não, avisa e devolve `None`. As funções `atualizar` e `excluir` usam a `buscar`, então a lógica de procurar existe em um lugar só.

### Create: `criar()`

1. Calcula o novo ID:

   ```python
   novo_id = max((item["id"] for item in dados), default=0) + 1
   ```

   Pega o maior ID da lista e soma 1. O `default=0` evita erro quando a lista está vazia (o primeiro ID será 1).
2. Pede o nome e a reclamação com `ler_texto`.
3. Monta o dicionário `{"id": novo_id, "nome": nome, "queixa": queixa}` e o adiciona ao final da lista com `append`.
4. Chama `salvar` e mostra o número do protocolo.

**Por que `max` e não `len`?** Imagine a lista com os IDs 1, 2 e 4 (o 3 foi excluído). Com `len(dados) + 1`, o novo ID seria 4, que já existe. Com `max + 1`, seria 5, que está livre.

### Read: `listar()`

Se a lista estiver vazia, mostra uma mensagem. Caso contrário, um `for` percorre a lista e imprime uma linha por reclamação, no formato `[id] nome: queixa`. Nada é alterado no arquivo.

### Update: `atualizar()`

1. Chama `buscar` para encontrar a reclamação pelo ID.
2. Se achou, pede o novo texto com `ler_texto` e faz `item["queixa"] = novo_texto`.
3. Chama `salvar`.

Um detalhe importante: a `buscar` devolve o **próprio dicionário que está dentro da lista**, e não uma cópia. Por isso, alterar `item["queixa"]` já altera a lista, e basta salvá-la. O `id` e o `nome` não mudam.

### Delete: `excluir()`

1. Chama `buscar` para encontrar a reclamação.
2. Pergunta `Excluir mesmo? (s/n)`. O `.strip().lower()` aceita `s` ou `S`, e qualquer outra resposta cancela.
3. Se confirmado, `dados.remove(item)` tira o item da lista, e o `salvar` grava a lista sem ele.

### Menu principal: `main()`

A função carrega os dados **uma única vez** e entra em um `while True`. A cada volta, ela limpa a tela, mostra o menu e lê a opção:

- `0` encerra o laço com `break`;
- uma opção válida chama a função certa por meio de um dicionário, `acoes = {"1": criar, "2": listar, "3": atualizar, "4": excluir}`, sem a necessidade de vários `if/elif`;
- qualquer outra coisa mostra "Opção inválida.";
- no fim de cada volta, o programa espera um Enter, para dar tempo de ler o resultado antes de limpar a tela.

Como todas as funções recebem a **mesma lista**, as alterações feitas em uma opção continuam valendo nas seguintes. O `if __name__ == "__main__"` no final garante que o menu só inicie quando o arquivo é executado diretamente.

## Versão visual (HTML)

A página `reclamacoes.html` segue a mesma lógica do CRUD do Python:

- **Criar:** o novo `id` é o maior `id` + 1; nome e reclamação não podem ficar vazios.
- **Listar:** tabela com protocolo, nome e reclamação, com campo de busca.
- **Atualizar:** o botão **Editar** altera somente a reclamação.
- **Excluir:** o botão **Excluir** pede confirmação antes de remover.
- **Conteúdo do JSON agora:** mostra, em tempo real, o JSON resultante das alterações.

Como o navegador não grava direto na pasta do computador, o fluxo é:

1. Clique em **Abrir reclamacoes.json** (ou em **Começar com lista vazia**).
2. Faça as alterações na página.
3. Clique em **Baixar reclamacoes.json** e substitua o arquivo antigo na pasta do Python.

Enquanto o arquivo não for baixado e substituído, o terminal continua vendo os dados antigos. Se a página for fechada com alterações não baixadas, o navegador avisa.

### Como a página funciona por dentro

- Ao escolher o arquivo, o navegador lê o texto e o `JSON.parse` o transforma em uma lista chamada `dados`. Antes de aceitar, a página confere se é uma lista e se cada item tem `id` (número), `nome` e `queixa` (textos).
- A lista fica **somente na memória da página**. Criar usa `push` (com o mesmo cálculo de maior `id` + 1), editar troca o campo `queixa` do item encontrado e excluir usa `filter` para montar a lista sem o item.
- Depois de cada operação, a função `desenhar()` refaz a tabela e o bloco "Conteúdo do JSON agora" a partir da lista.
- Ao baixar, o `JSON.stringify(dados, null, 4)` gera o texto e o navegador o entrega como arquivo `reclamacoes.json`.
- Os textos das reclamações entram na página com `textContent`, e não como HTML, então nada digitado pelo usuário é executado como código.

## Métodos JSON utilizados

No Python:

- `json.load(arquivo)`: lê um arquivo JSON e o transforma em estruturas Python (aqui, uma lista de dicionários).
- `json.dump(dados, arquivo, ensure_ascii=False, indent=4)`: grava a lista em arquivo JSON. `ensure_ascii=False` mantém os acentos e `indent=4` organiza a indentação em quatro espaços.

No JavaScript (HTML):

- `JSON.parse(texto)`: equivalente ao `json.load`; transforma o texto do arquivo em lista.
- `JSON.stringify(dados, null, 4)`: equivalente ao `json.dump`; transforma a lista em texto JSON com indentação de quatro espaços.

## Organização e indentação

O projeto adota quatro espaços por nível de indentação no Python e no JSON. No HTML, CSS e JavaScript da interface, a indentação é de dois espaços.

A indentação facilita a leitura e a manutenção, mas não altera o funcionamento dos dados.

## Limitações conhecidas

- Se a gravação do arquivo falhar (por exemplo, disco cheio), o programa em terminal não trata esse erro e encerra.
- Um arquivo `reclamacoes.json` vazio (0 bytes) é tratado como corrompido pelo terminal.
- Terminal e página HTML não compartilham os dados em tempo real: é preciso baixar o JSON da página e substituir o arquivo da pasta.
- O sistema é de uso local e para um usuário por vez.

## Observações

- O Python utiliza apenas duas bibliotecas da própria instalação: `json` e `os`.
- Não há banco de dados SQL: a persistência é feita em um arquivo JSON.
- A gravação é feita primeiro em um arquivo temporário (`reclamacoes.json.tmp`) e depois substitui o arquivo principal com `os.replace`, reduzindo o risco de corrupção durante a escrita.
- Se o JSON estiver corrompido, o terminal encerra com a mensagem "Arquivo JSON corrompido" e o HTML recusa o arquivo.
- Para reiniciar os dados, apague `reclamacoes.json`. Ele será criado de novo no próximo cadastro.
