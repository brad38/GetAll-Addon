# Quatro integrações Naruto — contratos oficiais de 28/11/2026

As quatro receitas permanecem **experimental**, com SDK mínimo **1.5.73**.
Os arquivos de lançamento oficiais, seus tamanhos, SHA-256, inventários e os
hashes exatos das receitas estão em [contracts.json](contracts.json).

Esta rodada implementa a preparação no Desktop e a descrição no GetAll.
Não houve instalação com mídia original, primeiro boot nem teste de
jogabilidade. A evidência de funcionamento dos projetos upstream é tratada
separadamente no catálogo, em
`docs/audits/ports-20261128/AVALIACAO.md`. Um ZIP correto, a execução das
ferramentas ou um teste sintético não promovem a receita a `validated`.

## Projetos e mídia admitida

| Projeto | Pacote Windows | Mídia admitida e identidade |
| --- | --- | --- |
| Naruto: Rise of a Ninja | `v0.4.2-beta` | ISO Xbox 360 ou pasta completa US-2021; Title ID `555307E5`; todos os 102 arquivos conferidos pelo manifesto oficial de tamanho e XXH3-128 |
| Naruto: The Broken Bond | `v0.2.0-beta` | ISO Xbox 360 ou pasta completa; Title ID `55530825`, Media ID `09FFE047`, versão `0.0.0.3`; SHA-256 oficial de `default.xex` |
| Naruto Storm Generations — Port Nativo | `v0.3.5` | ISO ou pasta completa NTSC-U Xbox 360; Title ID `4E4D0842`, Media ID `05438F06`, versão `0.0.0.5`; SHA-1 e tamanho oficiais de `default.xex` |
| Naruto: Clash of Ninja 2 | `v1.7.2` | Disco GameCube americano `GNUEDA`, ISO/GCM; SHA-1 oficial de `main.dol` |

O launcher de Clash of Ninja também conhece outras edições. Elas não são
admitidas por este perfil. O pacote Windows de Storm continua fixado em
`v0.3.5`: a versão `v0.4.16` observada na pesquisa corresponde ao Android.

## Rise of a Ninja

Fontes primárias, fixadas no commit
`421bd5500059cf2d00f37276949d51db767f76b8`:

- [Procedimento e dependências](https://github.com/jorjbarbosa/naruto-rise-recomp/blob/421bd5500059cf2d00f37276949d51db767f76b8/docs/build-and-run.md).
- [Manifesto dos arquivos originais](https://github.com/jorjbarbosa/naruto-rise-recomp/blob/421bd5500059cf2d00f37276949d51db767f76b8/app/src/game_files_manifest.inc).
- [Leitor e identidade do jogo](https://github.com/jorjbarbosa/naruto-rise-recomp/blob/421bd5500059cf2d00f37276949d51db767f76b8/app/src/game_image.cpp).
- [Argumentos aceitos](https://github.com/jorjbarbosa/naruto-rise-recomp/blob/421bd5500059cf2d00f37276949d51db767f76b8/app/src/launch_arguments.h).

O Desktop copia os 102 arquivos do manifesto oficial, totalizando
4.645.685.331 bytes, e confere tamanho e XXH3-128 durante a cópia.
Isso inclui `AI2C.dll`, um módulo do Xbox 360 original. Sua admissão é
específica ao manifesto e checksum oficiais; não libera DLLs arbitrárias
na mídia nem transforma esse módulo em biblioteca Windows.

O `default.xex` tem 7.516.160 bytes e XXH3-128
`8ff9ceaf48411fcc02a1f75205a9fbf6`.
O runtime recebe a opção oficial `--game_data_root=<pasta game>`.
Configuração, saves, mods e DLC continuam sob controle do runtime oficial;
não há alteração do template, shaders, renderer ou opções de telemetria.

## The Broken Bond

Fontes primárias, fixadas no commit
`9ba129837be8066658e27ed9089b90fdff9b6c37`:

- [Procedimento oficial](https://github.com/jorjbarbosa/broken-bond-recomp/blob/9ba129837be8066658e27ed9089b90fdff9b6c37/docs/build-and-run.md).
- [Identidade no importador oficial](https://github.com/jorjbarbosa/broken-bond-recomp/blob/9ba129837be8066658e27ed9089b90fdff9b6c37/launcher/src/game_files.cpp).
- [Leitor da mídia](https://github.com/jorjbarbosa/broken-bond-recomp/blob/9ba129837be8066658e27ed9089b90fdff9b6c37/src/game_image.cpp).
- [Argumentos aceitos](https://github.com/jorjbarbosa/broken-bond-recomp/blob/9ba129837be8066658e27ed9089b90fdff9b6c37/src/launch_arguments.h).

O `default.xex` deve corresponder ao SHA-256 publicado
`8f70e79443e36b38e44b6a105dad51fb8909fb615d982753cabaac9b15f0d576`.
A pasta exige os dados `naruto.bf`, `xeshader.sdb`, `naruto.sra`,
`naruto_clip.sra`, `naruto_sound.sra` e `naruto_stream.sra`.
A importação reutiliza o leitor Xbox 360 existente e a inicialização usa
`--game_data_root=<pasta game>`. O hash do XEX permanece obrigatório
mesmo quando os IDs do cabeçalho coincidem.

## Dependências Microsoft de Rise e Broken Bond

Os pacotes upstream não contêm as bibliotecas Visual C++ importadas.
Rise documenta essa dependência; os imports PE de ambos os pacotes também
a demonstram. A preparação reutiliza o pacote Microsoft **14.44.35211**
já fixado pelo Desktop e instala as DLLs somente na pasta desses jogos.

A extensão opcional do extrator preserva o comportamento dos outros
perfis. Naruto recebe `msvcp140.dll`, `msvcp140_1.dll`,
`msvcp140_2.dll`, `msvcp140_atomic_wait.dll`, `vcruntime140.dll` e
`vcruntime140_1.dll`, com suas licenças oficiais. O instalador
Microsoft não é executado e nenhum arquivo do Windows é substituído.

O pacote, os intervalos CAB e cada componente têm hashes fixos. Foram
comparados 43 grupos de imports PE dos EXE/DLL de Rise/Bond com os
exports reais desse pacote: **nenhum símbolo solicitado estava ausente**.
A comparação lê os binários como dados; não executa os jogos.

- [Componentes reais e hashes](microsoft-components.json).
- [Resultado da comparação de imports/exports](microsoft-import-export-verification.json).
- [Script de reprodução](verify_imports.py).
- [Microsoft: implantação local e bibliotecas adicionais](https://learn.microsoft.com/en-us/cpp/windows/deployment-in-visual-cpp?view=msvc-170).

A validação de inicialização confere novamente os hashes dessas DLLs e
licenças. As bibliotecas locais permanecem vinculadas ao perfil e ao
pacote Microsoft registrado; uma atualização exige revalidar esse pin.

## Storm Generations

[README oficial no commit da tag Windows](https://github.com/Masterllgod/naruto-storm-generations-port-nativo/blob/56722ead9fcd1220b918c26852c64f55857cb796/README.md).

O XEX original precisa ter 11.120.640 bytes e SHA-1
`644359009af057b70fbdb0d48604222141416729`.
A pasta exige os recursos indicados pelo projeto, incluindo `nxeart`
e as árvores de CPK, áudio, sistema e interface.

O launcher é fechado e não publica uma opção de linha de comando para a
pasta do jogo. O Desktop importa a mídia em `game` e conserva a ação
oficial: na primeira abertura, clicar em **ESCOLHER PASTA**, selecionar
essa pasta e depois **JOGAR**. A ação continua visível nos passos da
instalação concluída e em `ABRIR-NARUTO-STORM.txt`.
Nenhuma opção, arquivo de configuração ou mecanismo de seleção foi
inventado para eliminar essa etapa.

## Clash of Ninja 2

Fontes primárias, fixadas no commit
`6f112e0292ed6ac010852c73803b7f134c51e686`:

- [Launcher e comandos](https://github.com/mapleleafjack/ClashOfNinja-recomp/blob/6f112e0292ed6ac010852c73803b7f134c51e686/docs/LAUNCHER.md).
- [Procedimento de compilação](https://github.com/mapleleafjack/ClashOfNinja-recomp/blob/6f112e0292ed6ac010852c73803b7f134c51e686/docs/BUILDING.md).
- [Sequência implementada pelo launcher](https://github.com/mapleleafjack/ClashOfNinja-recomp/blob/6f112e0292ed6ac010852c73803b7f134c51e686/launcher/src/app_jobs.cpp).
- [Catálogo de discos admitidos pelo upstream](https://github.com/mapleleafjack/ClashOfNinja-recomp/blob/6f112e0292ed6ac010852c73803b7f134c51e686/launcher/src/catalog.cpp).

O perfil segue o caminho Windows/MinGW do launcher:

1. Verifica o pacote original de launcher/fontes e obtém a toolchain
   oficial da mesma tag, sob demanda e com SHA-256 fixo.
2. Executa `NarutoLauncher.exe --make-project <pasta>` e verifica os seis
   arquivos do projeto `naruto2`.
3. Confere `GNUEDA`, a tabela de arquivos e o SHA-1 do DOL antes de
   invocar o extrator oficial. Não utiliza `--no-verify`.
4. Executa o Python/extrator, `dtk dol split`, CMake e Ninja oficiais.
   Python, MinGW, SDL2 e os demais executáveis vêm da toolchain verificada.
5. Mantém fontes, ferramentas, mapas, dados originais e logs no resultado.
   O jogo compilado inicia em `naruto2`, com recursos relativos a
   `rom/disc`, conforme o runtime oficial.

O SHA-1 do DOL é `2440b77fad91e1892d1769ff8650852244e64415`.
O requisito de pasta Windows sem espaços vem do launcher upstream e é
verificado antes da preparação. `GCN_OPENXR=OFF` reproduz a seleção
do caminho MinGW feita pelo próprio launcher; não é uma alteração
inventada para contornar uma falha de compilação.

O comando oficial `--make-project` foi executado em staging isolado,
com saída zero, e produziu os arquivos registrados em
[clash-official-project-manifest.json](clash-official-project-manifest.json).
Isso comprova a geração do projeto, sem mídia, janela do jogo ou boot.

## Recuperação, segurança e limites das verificações

Antes de retomar, cada perfil verifica o recibo, o pacote fixo e o
inventário completo da instalação parcial. Identidade de título/revisão inválida é rejeitada
antes do fingerprint completo ou do download de ferramentas. Seleção
cancelada preserva o estágio e o pacote. A preparação usa a transação
existente, com publicação do resultado apenas após sucesso.

A inicialização exige estado concluído/verificado, executável registrado,
inventário original íntegro e identidade original do XEX/DOL. Também
rejeita executáveis adicionais não registrados na pasta do runtime.
Arquivos originais não são distribuídos pelo addon.

A automação não foi executada com uma ISO/pasta original nesta rodada.
A cópia completa de Bond/Storm, a compilação real de Clash e o primeiro
boot dos quatro jogos ainda precisam dessa verificação. As verificações
sintéticas são separadas e não afirmam que essas etapas ocorreram.

## Reprodução dos testes

No harness `Tests/AddonInfrastructure` do Desktop:

```powershell
dotnet run --project Tests/AddonInfrastructure -- --naruto-policy
dotnet run --project Tests/AddonInfrastructure -- --naruto-official <getall-root> <naruto-cache> <evidence>
dotnet run --project Tests/AddonInfrastructure -- --naruto-tools <naruto-cache> <evidence>
dotnet run --project Tests/AddonInfrastructure -- --naruto-microsoft <vc-redist-x64-14.44.35211.exe> <evidence>
python docs/validations/naruto-20261128/verify_imports.py <naruto-cache>
```

O teste de arquivos oficiais usa os ZIPs reais já verificados, exercita
staging, cancelamento, mídia inválida e adulteração do runtime. O teste
de ferramentas executa os comandos de versão da toolchain e o
`--make-project` oficial. O teste Microsoft compara o contrato anterior
de três DLLs, o contrato Naruto de seis DLLs e a rejeição de DLL alterada.
Os logs do harness e o recibo `naruto-official-staging.json` registram
o resultado observado da rodada integrada.

O cache desta rodada está em
`C:\Users\bradg\Downloads\GetAll-R18\naruto-new-games-cache`.
Ele preserva os ZIPs originais, fontes consultadas e provas de ferramenta.
O script de imports usa o subdiretório `msvc-proof` desse cache, onde
ficam os componentes extraídos dos CABs verificados.

## Resultado observado no harness integrado

Em 28/11/2026, os aliases finais terminaram com exit code 0:

| Verificacao | Resultado | Registro |
| --- | --- | --- |
| Pacotes reais, staging e negativos dos quatro Naruto | 28 verificacoes aprovadas | [naruto-official.log](naruto-official.log) |
| Toolchain e gerador oficial Clash | 8 verificacoes aprovadas | [naruto-tools.log](naruto-tools.log) |
| Runtime Microsoft e regressao do extrator | 3 verificacoes aprovadas | [naruto-microsoft.log](naruto-microsoft.log) |

Os metadados, hashes do harness/SDK e comandos estao em
[test-results.json](test-results.json). O recibo por receita e
[naruto-official-staging.json](naruto-official-staging.json).
O [log de politica](naruto-policy.log) registra a rodada integrada
anterior; as correcoes seguintes foram nas fixtures e na dependencia
Microsoft, sem alterar as verificacoes de politica.

Esses resultados nao incluem instalacao com midia original, primeiro
boot ou jogabilidade.
