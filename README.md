![MGR NES OS · Maniaco Game Room](imagens/banner.webp)

# MGR NES OS

**[English](README.en.md)**

Menu próprio para o **clone do EverDrive N8** (NES / Famicom), em português e inglês, com imagem de cada jogo ao lado da lista, trapaças por jogo, favoritos, recentes e 9 temas, e o **MGR NES OS · Gerenciador**, aplicativo para Windows que prepara o cartão SD.

Um projeto [Maniaco Game Room](https://www.maniacogameroom.com.br/).

> **Leia antes:** testado em **dois** clones do EverDrive N8: um com **CPLD 2** (placa **V3.0 2024.1**) e um com **CPLD 1** (veja [Qual é o seu cartucho](#qual-é-o-seu-cartucho)). Outras placas, inclusive o EverDrive N8 original da Krikzz, não foram testadas e podem não ligar com este sistema. O sistema fica no **cartão SD** (pasta `EDFC`), nada é gravado na memória do cartucho: para voltar, basta copiar de volta os arquivos do sistema antigo (veja o [manual](MANUAL.md)), sem apagar a pasta `EDFC`, que guarda os seus saves. **Faça uma cópia do cartão antes.**

![Pasta do console, lista com imagem e ficha, e Menu Principal em português e em inglês](imagens/menu-idiomas.png)

## O menu

- Liga direto na lista de jogos, com as pastas organizadas como você quiser.
- **Tela de título do jogo** ao lado da lista e **ficha do jogo** (produtora, gênero, ano, tamanho, mapper, jogadores, bateria e trapaças). **SELECT** mostra a imagem em tela cheia.
- **Trapaças Game Genie por jogo:** no menu do jogo você liga e desliga cada uma (até 5 ligadas ao mesmo tempo).
- **Favoritos** e **Recentes** (32 de cada), fixos no topo da lista.
- **9 temas** de cor, escolhidos em Opções.
- **Português ou inglês**, escolhido no Menu Principal.
- **Save state** como no sistema de fábrica e também em jogos que ele não atende, como **Castlevania III** (mapper 5), em 48 mappers a mais.
- **Jogos acima de 512 KB**, arquivos **UNIF** (`.unf`, `.unif`) e músicas **NSF/NSFe**.
- **Famicom Disk System** como no sistema de fábrica (não pede BIOS externa).
- **FDS em cartuchos com CPLD 1** (veja Info Sistema), onde o FDS de fábrica trava com a tela cinza: com a sua BIOS do FDS em `EDFC\DISKSYS.ROM`, o menu abre os `.fds` pelo núcleo FDS do [OpenFirmware N8](https://github.com/LuiskAycardi/OpenFirmware-EverDrive-N8-ChinaVersion), de LuiskAycardi.
- **Capas: SIM / NÃO** nas Opções: com NÃO, a lista usa a linha inteira e não procura capas.
- Pastas com mais de 254 jogos abrem como uma lista contínua.
- Jogos **NES 2.0 com mapper acima de 255** (por exemplo Quest Forge, mapper 268) rodam quando há núcleo para eles; sem núcleo, o menu avisa e volta à lista.
- Imagem própria para as pastas `Nes` e `Famicom Disk System`; a pasta `EDFC` fica escondida.
- **Tela de abertura** MGR ao ligar o cartucho, antes da lista.

![Imagem e ficha do jogo nos 9 temas](imagens/menu-temas.png)

## O aplicativo: MGR NES OS · Gerenciador

![Aplicativo, página NES](imagens/app-nes.png)

Uma página para o **NES** e outra para o **Disk System**. Com ele você:

1. escolhe a **pasta de ROMs do computador** (ou arquivos soltos, inclusive `.zip`), ou lê os **jogos que já estão no cartão**;
2. identifica cada jogo pelo banco No-Intro;
3. **baixa a tela de título e as trapaças** e converte para o formato do console, no seu computador;
4. confere a lista: prévia da imagem com a ficha, **enviar, colar ou escolher outra** capa, buscar, enviar, ver ou renomear trapaças, escolher os dados da ficha, mudar o nome no cartão, incluir ou tirar jogos;
5. escolhe as **pastas de cada console** (só o console, por letra, por região, os dois, ou **as mesmas subpastas do computador**) e, se quiser, organiza do mesmo jeito os jogos que já estão no cartão, mantendo inteiras as pastas que você marcar;
6. vê o **plano arquivo por arquivo** e só grava depois do seu "sim". **ROM que já está no cartão nunca é trocada, apagada nem renomeada**, e só muda de pasta se você mandar organizar; o que for substituído vai antes para um backup no PC;
7. instala o sistema (pasta `EDFC`), as imagens nos 9 temas e as imagens das pastas, também num cartão novo ou formatado.

![Aplicativo, página Disk System](imagens/app-fds.png)

Português ou inglês, temas de cor do programa e atualização pelo próprio programa, conferida por SHA-256 (**Ajuda > Verificar atualizações…**).

## Como usar

1. Baixe o **`MGR-NES-OS-Gerenciador.exe`** em **[Releases](../../releases)** (um arquivo só, sem instalar).
2. **Copie o cartão SD inteiro para o PC** (principalmente as pastas `EDFC` e de saves).
3. Abra o programa, escolha a pasta das ROMs em **NES** e em **Disk System** e clique em **Ler pasta e preparar** (ou **Ler jogos do cartão**).
4. Em **Gravar no cartão**, escolha o cartão, confira o plano e grave.
5. Ponha o cartão no cartucho e ligue o console.

Passo a passo, controles e como voltar ao sistema original: **[Manual](MANUAL.md)**.

## Requisitos

- Clone do EverDrive N8 com CPLD 2 ou CPLD 1 (veja [Qual é o seu cartucho](#qual-é-o-seu-cartucho)), com o cartão que já funciona nele.
- Windows 10 ou 11 e internet. 
- Cartão SD em **FAT16 ou FAT32, com unidade de alocação de 32 KB ou mais**. Com menos, o cartucho dá erro 58 ao abrir um jogo com bateria depois do primeiro save (o [manual](MANUAL.md) mostra como formatar).

## Qual é o seu cartucho

Há clones do EverDrive N8 iguais por fora e diferentes por dentro. O que separa os dois testados é o número do **CPLD**, que aparece em **START > Info Sistema**.

| | Cartucho com **CPLD 2** (placa V3.0 2024.1) | Cartucho com **CPLD 1** |
|---|---|---|
| Disk System no sistema de fábrica | funciona | tela cinza ou embaralhada, trava |
| Como montar o cartão | gravar pelo Gerenciador | gravar pelo Gerenciador e, em **Gravar no cartão**, escolher a sua BIOS do Disk System (`DISKSYS.ROM`, 8 KB) |

O resto é igual nos dois: mesmo programa, mesmo sistema, mesmas opções. Com CPLD 2, não escolha a BIOS: o Disk System de fábrica já funciona, e o outro caminho não foi testado nesse cartucho. A BIOS é da Nintendo e não vem com o programa.

| Cartucho com CPLD 2 | Cartucho com CPLD 1 (EverGenesis-N8 / N8-Plus) | Info Sistema do cartucho com CPLD 1 |
|---|---|---|
| ![Clone do EverDrive N8 com CPLD 2, placa V3.0 2024.1](imagens/cartucho-cpld2.webp) | ![Clone EverGenesis-N8 (N8-Plus) com CPLD 1](imagens/cartucho-cpld1.webp) | ![Info Sistema: OS 13, Bios 5, CPLD 1](imagens/info-sistema-cpld1.webp) |

## Limites conhecidos

- Versão **1.2.0**, a sexta publicada.
- Jogos acima de 512 KB param por instantes para ler do cartão. Os dos mappers 163 e 227 não abrem.
- UNIF e NSF/NSFe só foram testados em simulação. O Gerenciador não copia esses arquivos: ponha no cartão pelo Windows.
- Os jogos de mapper 5 passaram para um núcleo aberto, que não tem as trapaças de fábrica.
- Com a **base de artes prontas** (botão **Baixar artes**, 85 MB, uma vez só), as capas dos 9 temas saem em segundos. Só a imagem que não está na base é convertida no PC.
- Trapaças só para jogos de NES (Game Genie, até 15 por jogo na lista, 5 ligadas ao mesmo tempo).
- O aplicativo ainda não tem editor de temas.
- A ficha do jogo depende de o jogo estar na lista de dados do programa; sem dados, mostra só tamanho e mapper.

## Créditos

**[OpenFirmware N8](https://github.com/LuiskAycardi/OpenFirmware-EverDrive-N8-ChinaVersion)**, de **Luis Carlos Aycardi Salgado** ([LuiskAycardi](https://github.com/LuiskAycardi)): firmware livre para o EverDrive N8, sob a **GPL-3.0-or-later**. Vêm dele, no MGR NES OS:

- os núcleos dos mappers extras e dos jogos grandes (`100` a `109`, `111` a `117`, `119`, `121`, `122`, `124` e `218.RBF`) e as rotas deles no `MAPROUT.BIN` e no `FDSROUT.BIN`;
- o núcleo do Disk System para cartuchos com CPLD 1 (`248.RBF`);
- o `FDSOS.BIN` e os arquivos `FDSOSX`, `FDSLANG` e `FDSNSF.BIN`, uma versão modificada do OS dele. A fonte está em [codigo-fonte-fdsos](codigo-fonte-fdsos/).

Esses arquivos seguem a GPL, não a licença do MGR NES OS. Versões e código-fonte de cada um: [LICENCA.md](LICENCA.md#componentes-do-openfirmware-n8-gpl-30-or-later).

Licença: [LICENCA.md](LICENCA.md). Sem ROMs. Projeto independente, sem ligação com a Nintendo ou a Krikzz.
