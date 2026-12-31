# Manual do MGR NES OS

**[English](MANUAL.en.md)** · [Voltar ao README](README.md)

## 1. Antes de começar

1. **Copie o cartão SD inteiro para o PC**, principalmente a pasta `EDFC` (o sistema do cartucho) e os saves. É essa cópia que permite voltar ao sistema original.
2. Tenha as suas ROMs (`.nes` e `.fds`, soltas ou em `.zip`) numa pasta do computador, ou já no cartão. O programa **não traz ROMs**.
3. O cartão precisa estar em **FAT16 ou FAT32, com unidade de alocação (cluster) de 32 KB ou mais**. Com menos, o cartucho dá **erro 58** ao abrir um jogo com bateria depois do primeiro save. O Windows costuma formatar cartões de 8 a 16 GB em FAT32 com 8 KB: ao formatar (botão direito na unidade > **Formatar**), escolha **32 kilobytes** em "Tamanho da unidade de alocação". **Formatar apaga o cartão: copie tudo para o PC antes.** O plano de gravação avisa quando o cartão está com menos de 32 KB.
4. **Veja qual é o seu cartucho** em **START > Info Sistema** (no menu de fábrica, Device Info). Com **CPLD 2**, o cartão é montado só pelo Gerenciador. Com **CPLD 1**, o Disk System de fábrica trava: ao gravar, escolha também a sua BIOS do Disk System (`DISKSYS.ROM`, 8 KB) em **Gravar no cartão** (seção 4). Fotos e tabela no [README](README.md#qual-é-o-seu-cartucho).


## 2. O Gerenciador

Abra `MGR-NES-OS-Gerenciador.exe`. À esquerda: **NES**, **Disk System**, **Sistema** e **Gravar no cartão**. Ao abrir, o programa confere se saiu versão nova e mostra um aviso na barra da esquerda (desligue em **Ajuda > Verificar ao abrir o programa**). Clique no aviso ou em **Ajuda > Verificar atualizações…** para ver as novidades e **Baixar e atualizar**: o programa baixa o `.exe` novo, confere o SHA-256, troca o arquivo e abre de novo (o anterior fica ao lado como `.exe.anterior`). **Ajuda > Manual** abre este manual.

### Pôr jogos do computador no cartão

1. Na página **NES** (e depois na **Disk System**), **Procurar…** a pasta das ROMs e **Ler pasta e preparar** (ou **Adicionar ROMs…**). O programa identifica os jogos e baixa a tela de título e as trapaças.
2. Confira a lista. À direita, para o jogo escolhido: a prévia da capa com a ficha, como vão aparecer no console, **Nome no cartão**, **Capa** (enviar, colar, escolher outra, tirar), **Cheats** (enviar, buscar, ver) e **Incluir / tirar do cartão**.
3. **Opções ▸** define o nome no cartão, a região preferida, as pastas do console, se as capas e trapaças são baixadas ao ler a pasta e se as que já existem são baixadas de novo.

### Pastas dos jogos

Em **Opções ▸**, **Pastas deste console** escolhe como os jogos ficam dentro de `Nes` e de `Famicom Disk System`: **Só a pasta do console**, **Console e letra**, **Console e região** ou **Console, região e letra**.

- **As mesmas subpastas do computador**: mantém a sua organização. As subpastas da pasta escolhida em **Procurar…** vão para a raiz do cartão com os jogos dentro (`Traduzidas\RPG` no PC vira `Traduzidas\RPG` no cartão). A ROM solta na pasta escolhida vai para `Nes` ou `Famicom Disk System`. Se as pastas de NES e de Disk System estão juntas no PC, escolha a mesma pasta nas duas páginas e marque esta opção nas duas. Acentos saem do nome da pasta, e uma pasta chamada `Favoritos` ou `Recentes` ganha `(PC)` no nome, porque o menu usa esses nomes para as listas dele. Os jogos que já estão no cartão não mudam de lugar. A imagem de pasta só aparece em `Nes` e `Famicom Disk System`.

- **Organizar também os jogos que já estão no cartão (mudam de pasta)**: desmarcado, os jogos do cartão ficam onde estão. Marcado, eles vão para `Nes` e `Famicom Disk System` do jeito escolhido. Cada mudança aparece no plano antes de gravar. Jogo com o mesmo nome de outro no destino fica onde está, e só pasta que ficou vazia é removida.
- **Pastas a manter…** lista as pastas do cartão. A pasta marcada vai inteira para dentro da pasta do console, sem separar os jogos (por exemplo, `Disk System\Hacks` vira `Famicom Disk System\Hacks`).
- Arquivo que não é ROM (um `.sav` ao lado do jogo, por exemplo) não é movido. Mudar um jogo de pasta pode tirar ele dos Favoritos e dos Recentes do console: favorite de novo.

### Ficha do jogo e nome das trapaças

- A ficha é gravada junto da capa, no idioma do programa: produtora, gênero, ano, tamanho, mapper, jogadores, bateria e trapaças.
- **Ficha geral…** escolhe quais dados aparecem em todos os jogos. **Ficha do jogo…** abre uma exceção só para o jogo escolhido, e **Usar ficha geral** desfaz a exceção.
- Para trocar o nome de uma trapaça, abra a lista de trapaças do jogo e clique com o **botão direito** no item. O nome vai sem acentos e com até 22 letras.

![Página NES](imagens/app-nes.png)

### Cartão que já tem jogos

**Ler jogos do cartão** lê as pastas do cartão, sem mexer nos arquivos, e completa as capas e as trapaças que faltam. A capa que já está no cartão aparece na prévia.

### Cartão novo ou formatado

Num cartão vazio, marque **Instalar ou atualizar o sistema MGR NES OS** e grave: o programa cria a pasta `EDFC` completa, com `MAPROUT.BIN` e os núcleos do cartucho (`EDFC\MAPS`), que só são gravados quando faltam, e as pastas `Favoritos`, `Recentes` e `EDFC\SAVE`. Os saves do cartão antigo são os arquivos de `EDFC\SAVE` da sua cópia: copie de volta para o mesmo lugar.

### Gravar

1. Em **Gravar no cartão**, escolha o cartão e marque o que quer:
   - **Instalar ou atualizar o sistema MGR NES OS**
   - **Gravar as capas e as fichas dos jogos**
   - **Capas para os 9 temas do menu** (desmarcado, só o tema MGR recebe capas: bem mais rápido)
   - **Capas das pastas dos consoles**
   - **Gravar os cheats por jogo**
   - **Refazer capas, fichas e cheats que o cartão já tem**
   - **Esconder a pasta EDFC na lista de jogos**
   - **BIOS do Disk System** (só cartucho com CPLD 1): **Escolher…** a sua `DISKSYS.ROM` de 8 KB, e o programa a grava em `EDFC`
2. Clique em **Preparar plano** para só conferir, ou em **Gravar no cartão…**. O plano mostra arquivo por arquivo o que será criado ou trocado.
3. Confirme. O que for substituído vai antes para um backup no PC (**Arquivo > Abrir o último backup**). Depois de gravar, o programa lê de volta e confere.
4. Use **Remover com segurança** do Windows antes de tirar o cartão.

Regras que o programa segue: ROM que já está no cartão nunca é trocada, apagada nem renomeada, e só muda de pasta quando **Organizar também os jogos que já estão no cartão** está marcado; `FAVS.DAT` e `RECENTS.DAT` só são criados quando faltam; o arquivo de trapaças de um jogo só é trocado quando você muda a lista no programa (o que foi ligado no console fica); `MAPROUT.BIN` e os núcleos do cartucho só são gravados quando faltam, com duas exceções que vão antes para o backup: a tabela `MAPROUT.BIN` de 512 bytes (a de fábrica ou a das versões 1.0.0 e 1.0.1) vira a de 1 KiB, que inclui os mappers NES 2.0 acima de 255, e a tabela e os núcleos do OpenFirmware N8 gravados pelas versões anteriores do programa são atualizados; as ROMs são copiadas em ordem alfabética; se o cartão mudar entre o plano e a gravação, nada é gravado.

**Base de artes prontas:** em **Gravar no cartão**, o botão **Baixar artes** (ou **Ajuda > Baixar a base de artes prontas**) baixa uma vez só um arquivo de 85 MB com 5.280 imagens já convertidas para os 9 temas. Com ele, as capas saem em segundos. A imagem que não está na base (uma capa sua, por exemplo) é convertida no PC.

> Sem a base, a primeira conversão de uma coleção grande leva tempo. Para começar rápido, grave só o tema MGR e marque os 9 temas depois.

![Página Disk System](imagens/app-fds.png)

## 3. Controles no console

| Onde | Botão | Faz |
|---|---|---|
| Lista | Cima / Baixo | move a seleção |
| Lista | Esquerda / Direita | troca de página |
| Lista | B | abre a pasta, ou o menu do jogo |
| Lista | A | volta à pasta anterior |
| Lista | SELECT | imagem do jogo em tela cheia |
| Lista | START | Menu Principal |
| Favoritos / Recentes | B | inicia o jogo |
| Favoritos / Recentes | SELECT | tira o jogo da lista |
| Favoritos / Recentes | A | volta |

A barra de baixo da tela sempre mostra os botões que valem naquela tela.

### Lista de jogos e Favoritos

![Menu do Jogo, tela de cheats, imagem em tela cheia e lista de Favoritos](imagens/menu-jogo.png)

- **Lista:** ao lado de cada jogo aparecem a tela de título e a ficha. **SELECT** mostra a imagem em tela cheia (terceiro quadro).
- **Favoritos** e **Recentes** (quarto quadro): a lista mostra o nome do jogo rolando, a imagem e a ficha. **B** inicia o jogo, **SELECT** tira o jogo da lista e **A** volta.

### Menu do Jogo (B sobre um jogo)

- **Iniciar jogo:** carrega o jogo.
- **Favoritar:** põe o jogo em Favoritos.
- **Cheats:** só aparece quando o jogo tem trapaças no cartão. Abre a lista de trapaças (segundo quadro): **B** liga ou desliga a trapaça marcada, **A** volta. Até 5 ficam ligadas ao mesmo tempo, e a escolha fica gravada para aquele jogo.

### Menu Principal (START)

![Menu Principal, Opções, Info Sistema e Sobre](imagens/menu-principal.png)

- **Favoritos** e **Recentes:** abrem as listas (também aparecem como pastas no topo da lista).
- **Opções** (segundo quadro). **B** troca o valor da linha marcada; **A** volta e grava.
  - **Volume do áudio:** **AL** (alto) ou **BX** (baixo).
  - **Ordenar lista:** **SIM** mostra pastas e jogos em ordem alfabética; **NÃO** usa a ordem em que estão no cartão.
  - **Reset p/ menu:** **SIM** faz o botão RESET do console voltar ao menu; **NÃO** reinicia o jogo.
  - **Tema:** um dos 9 temas de cores do menu (veja a imagem dos temas no README, seção "O menu").
  - **Salvar estado:** liga o save state (padrão **NÃO**).
  - **Salvar** e **Carregar:** as teclas do save state durante o jogo (padrão **BAIXO + START** salva e **CIMA + START** carrega).
  - **Capas:** **SIM** mostra a tela de título ao lado da lista; **NÃO** mostra os nomes na linha inteira e não procura capas (útil se a lista estiver lenta numa pasta grande).
- **English / Portugues:** troca o idioma do menu. A escolha fica gravada junto com as Opções.
- **Info Sistema** (terceiro quadro): versões do sistema (OS), da BIOS e do CPLD do cartucho, e a data do firmware.
- **Mappers:** a tela abaixo.
- **Sobre** (quarto quadro): nome do sistema, crédito e os botões da lista.

### Tela Mappers (Mappers Suportados)

![Tela Mappers, páginas 1 e 2](imagens/menu-mappers.png)

Lista os mappers que o cartucho roda com os núcleos do cartão (`EDFC\MAPS` e `MAPROUT.BIN`). No topo fica o total; quando não cabe numa tela, **ESQUERDA** e **DIREITA** trocam a página (**< 1/2 >**). Os números em destaque são os mappers com save state. Os mappers NES 2.0 acima de 255 (por exemplo **268**, **286** e **319**) aparecem no fim. Jogo de mapper que não está na lista não roda: o menu avisa e volta à lista.

## 4. Saves e save state

- Os saves de bateria continuam como no sistema de fábrica do cartucho.
- O save state funciona como no sistema de fábrica: ligue em **Opções** e use as teclas configuradas durante o jogo. Em jogos cujo mapper não tem save state, a tela mostra **Sem save state**.
- **Save state pelo OpenFirmware N8:** com **Salvar estado** em **SIM**, os jogos dos mappers 5, 30, 31, 37, 45, 46, 59, 60, 108, 114, 116, 121, 132, 136 a 139, 141, 143 a 145, 147, 153, 155 a 157, 159, 165, 172, 173, 176, 177, 187, 190, 192, 194, 195, 197, 208, 210, 215, 216, 228, 229, 238, 244, 249 e 250 (Castlevania III é o 5) e os jogos acima de 512 KB dos mappers que têm save state usam o motor do OpenFirmware N8, com as mesmas teclas. **CIMA + SELECT** abre um menu dentro do jogo (salvar, carregar, trocar o espaço, voltar ao menu). Os estados ficam em `EDFC\STATES`. Nesses jogos o **RESET** sempre volta ao menu. Os `.fds` também têm save state quando há `EDFC\DISKSYS.ROM`.
- **Jogos acima de 512 KB, UNIF e músicas NSF/NSFe:** abrem pela lista, com **B** e **Iniciar jogo**. Os jogos grandes param por instantes para ler do cartão: é normal. A partida de um UNIF com bateria só é gravada no **RESET**: aperte antes de desligar. O Gerenciador não copia `.unf`, `.unif`, `.nsf` e `.nsfe`: ponha no cartão pelo Windows.
- **Partidas antigas do mapper 5** (Just Breed, Uncharted Waters e outros): na 1.2.0 esses jogos usam outro núcleo, e não foi testado se ele lê a partida salva numa versão anterior. Guarde uma cópia de `EDFC\SAVE`.
- **Disk System:** funciona como no sistema de fábrica, sem BIOS externa. Em alguns cartuchos (os que mostram **CPLD 1** em Info Sistema), o jogo de FDS abre com a tela cinza ou embaralhada e trava, também no menu de fábrica. Nesse caso, escolha a sua BIOS do Disk System em **Gravar no cartão** (arquivo de 8 KB; ela é da Nintendo e não vem com o programa) e grave: ela vai para `EDFC\DISKSYS.ROM`. Com ela, o menu abre os `.fds` pelo núcleo FDS do OpenFirmware N8 (`EDFC\FDSOS.BIN` e `EDFC\MAPS\248.RBF`, gravados pelo programa): a tela fica preta uns segundos e o jogo começa. Ao apertar **RESET**, o progresso é gravado no próprio `.fds` e o cartucho volta ao menu: aperte sempre **RESET** antes de desligar. O jogo abre do mesmo jeito pela lista, pelos **Favoritos** e pelos **Recentes**.

## 5. Voltar ao sistema original

O sistema fica só no cartão, na pasta `EDFC`. **Não apague a pasta `EDFC`: os seus saves ficam dentro dela, em `EDFC\SAVE`.** Para voltar:

1. Da cópia que você fez na seção 1, copie para a pasta `EDFC` do cartão só os arquivos do sistema: `OS.BIN`, `MAPROUT.BIN`, os `OVL*.BIN` e os `OVE*.BIN`, substituindo os que estão lá.
2. Não copie por cima a pasta `EDFC\SAVE`: a da cópia é mais antiga que os saves que estão no cartão.
3. Os `FDS*.BIN`, `OVLFDS.BIN` e os núcleos novos em `MAPS` podem ficar: o sistema original não usa esses arquivos.

Para desfazer só a última gravação, use os arquivos do backup do programa (**Arquivo > Abrir o último backup**).

As capas, as fichas e as trapaças que ficam em `EDFC` não atrapalham o sistema original.

## 6. Problemas

| Sintoma | O que fazer |
|---|---|
| Jogo sem imagem | o nome do arquivo precisa ser o nome oficial (padrão No-Intro); leia a pasta de novo ou escolha a capa à mão |
| Ficha só com tamanho e mapper | o jogo não está nos dados do programa |
| Capas falharam ao baixar | verifique a internet e leia a pasta de novo |
| Erro 58 ao abrir um jogo com bateria | o cartão está com unidade de alocação menor que 32 KB: copie tudo para o PC, formate com 32 KB (seção 1) e copie de volta |
| Jogo sumiu dos Favoritos ou Recentes | ele mudou de pasta ao organizar: favorite de novo |
| Jogo de FDS com tela cinza ou embaralhada, travado | ponha a sua BIOS do FDS em `EDFC\DISKSYS.ROM` (seção 4) |
| Falta `EDFC/OVL*.BIN` na tela | grave o cartão com **Instalar ou atualizar o sistema** marcado |
| Erro A5 ao abrir um jogo grande, UNIF ou NSF | falta o `EDFC\FDSOS.BIN`: grave o cartão com **Instalar ou atualizar o sistema** marcado |
| Windows avisa "editor desconhecido" | o `.exe` não é assinado; confira o SHA-256 da release |

---

**Créditos:** Os núcleos dos mappers extras, os jogos acima de 512 KB, UNIF, NSF/NSFe, o save state nesses núcleos e o FDS em cartuchos com CPLD 1 vêm do [OpenFirmware N8](https://github.com/LuiskAycardi/OpenFirmware-EverDrive-N8-ChinaVersion), de **Luis Carlos Aycardi Salgado** ([LuiskAycardi](https://github.com/LuiskAycardi)), licença GPL-3.0-or-later. Detalhes em [LICENCA.md](LICENCA.md).

Um projeto [Maniaco Game Room](https://www.maniacogameroom.com.br/).
