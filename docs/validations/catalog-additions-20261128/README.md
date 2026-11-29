# Novos projetos do catálogo — SDK 1.5.73 / 28/11/2026

Esta revisão acrescenta **15 integrações experimentais** ao GetAll.
O catálogo passa a **122 jogos e 152 projetos**; o índice contém
**162 receitas: 151 experimentais, uma validada histórica e 10 desativadas**.
As 15 entradas novas exigem SDK **1.5.73**. A versão de addon prevista
para empacotar esta rodada é **1.5.79**.

O registro trata de implementação, pacotes reais, ferramentas oficiais e
fixtures. Não houve instalação ou compilação de jogo com mídia original,
primeiro boot nem gameplay nesta rodada. Os projetos permanecem
`experimental`; os resultados locais são distintos da evidência externa
de funcionamento mantida no catálogo.

## Contratos acrescentados

| Projeto | Tag | Receita |
| --- | --- | --- |
| `dbz-budokai-3-hd-collection` | `v1.5.7.1` | [schema 9](../../../recipes/dragon-ball-z-budokai-3-hd/dbz-budokai-3-hd-collection/v1.5.7.1.json) |
| `bt3-recomp` | `build-e22a34b` | [schema 9](../../../recipes/dragon-ball-z-budokai-tenkaichi-3/bt3-recomp/build-e22a34b.json) |
| `tenkaichi3decomp` | `v0.1.39.6` | [schema 9](../../../recipes/dragon-ball-z-budokai-tenkaichi-3/tenkaichi3decomp/v0.1.39.6.json) |
| `god-of-war-pc-otavix` | `build-e8b4637` | [schema 9](../../../recipes/god-of-war-2005/god-of-war-pc-otavix/build-e8b4637.json) |
| `gow-native-pc-vnnc1` | `v0.6.1` | [schema 9](../../../recipes/god-of-war-2005/gow-native-pc-vnnc1/v0.6.1.json) |
| `tobiichi-port` | `build-471c831` | [schema 9](../../../recipes/god-of-war-2005/tobiichi-port/build-471c831.json) |
| `gow-ascension-pc-otavix` | `build-1202db2` | [schema 9](../../../recipes/god-of-war-ascension/gow-ascension-pc-otavix/build-1202db2.json) |
| `gow-ascension-recomp` | `v0.2.0` | [schema 9](../../../recipes/god-of-war-ascension/gow-ascension-recomp/v0.2.0.json) |
| `gow-psp-recomp-chains-of-olympus` | `v1.6.0` | [schema 9](../../../recipes/god-of-war-chains-of-olympus/gow-psp-recomp-chains-of-olympus/v1.6.0.json) |
| `gow-psp-recomp-ghost-of-sparta` | `v1.6.0` | [schema 9](../../../recipes/god-of-war-ghost-of-sparta/gow-psp-recomp-ghost-of-sparta/v1.6.0.json) |
| `gow2hd-windows` | `build-2da08f3` | [schema 9](../../../recipes/god-of-war-ii-hd/gow2hd-windows/build-2da08f3.json) |
| `clashofninja-recomp-naruto2` | `v1.7.2` | [schema 9](../../../recipes/naruto-clash-of-ninja-2/clashofninja-recomp-naruto2/v1.7.2.json) |
| `naruto-rise-recomp` | `v0.4.2-beta` | [schema 9](../../../recipes/naruto-rise-of-a-ninja/naruto-rise-recomp/v0.4.2-beta.json) |
| `naruto-storm-generations-port-nativo` | `v0.3.5` | [schema 9](../../../recipes/naruto-shippuden-ultimate-ninja-storm-generations/naruto-storm-generations-port-nativo/v0.3.5.json) |
| `broken-bond-recomp` | `v0.2.0-beta` | [schema 9](../../../recipes/naruto-the-broken-bond/broken-bond-recomp/v0.2.0-beta.json) |

Os contratos completos, hashes das receitas e snapshots das fontes
Desktop/GetAll estão em [implementation-review.json](implementation-review.json).
Os hashes registram os arquivos revisados no checkout; não representam
um commit Desktop/GetAll ainda não publicado.

A resolução dos cinco downloads novos de fontes usa o mesmo perfil fechado
quando falta uma receita remota. A validação do recibo confere projeto,
GameId, repositório, tag, URL, tamanho e SHA-256 antes da preparação.

## Resultados atribuídos

| Verificação | Resultado observado | Prova |
| --- | --- | --- |
| Kits oficiais GOW | Seis projetos passaram; os quatro kits de fontes passaram com receita e fallback; recibos redirecionados foram rejeitados | [gow-official-final.log](gow-official-final.log) |
| Políticas GOW | Aprovadas | [gow-policy-final.log](gow-policy-final.log) |
| Contratos upstream GOW | Três provas aprovadas: título incorreto no importador Ascension, dependências Gow2HD e transporte real de stdin Tobiichi | [gow-upstream-contracts-results.json](gow-upstream-contracts-results.json) |
| God of War PSP | 40 checks de contratos e inicialização; preflight oficial recusa mídia sintética inválida | [contratos PSP](../gow-psp-20261128/contracts.log), [preflight](gow-psp-native-preflight.log) |
| Dragon Ball | Três ZIPs reais, identidade/recibo, mídia inválida e fallback BT3; conversor AFS oficial com dados autorais e 30 gitlinks conferidos | [resultados Dragon Ball](../dragonball-20261128/results.json) |
| Naruto | 28 checks de kits reais, oito de ferramentas Clash, três Microsoft; 39 checks de política registrados na rodada anterior | [resultados Naruto](../naruto-20261128/test-results.json) |
| Regressão C# | Exit 0; 2.525 linhas iniciadas por `PASS ` | [csharp-full-regression.log](csharp-full-regression.log) |
| Parser Desktop | 162 corretas de 162, zero falhas | [getall-parser.json](getall-parser.json) |
| Python GetAll | 86 testes, OK | [getall-tests.log](getall-tests.log) |
| Catálogo | 18 testes, OK; 122 jogos/152 projetos no validador | [catalog-tests.log](catalog-tests.log), [catalog-validator.log](catalog-validator.log) |
| Build do harness após o fallback | Zero erros e zero avisos | [build-fallback.log](build-fallback.log) |

Os erros de recibo presentes no log GOW são os casos negativos esperados;
cada projeto termina com seu marcador `GOW_CATALOG_OFFICIAL_PASS`.
As 2.525 linhas de checks C# não incluem os marcadores adicionais de resumo
e não equivalem a 2.525 instalações de jogos.

O conversor AFS, o leitor PSP e o gerador Clash são ferramentas oficiais.
Sua compilação ou execução sem mídia original não é registrada como build,
boot ou gameplay de um jogo.

## Evidência por família

- [Naruto](../naruto-20261128/README.md): manifests dos ZIPs, identidade dos XEX/DOL, gerador oficial e bibliotecas Microsoft privadas. Storm mantém a seleção inicial de pasta no launcher oficial.
- [God of War PSP](../gow-psp-20261128/LAUNCH-REVIEW.md): edições USA separadas, stamp/runtime/imagem, bloqueio do executável alternativo MSVC e da configuração que redirecionaria a raiz.
- [Dragon Ball](../dragonball-20261128/README.md): procedimentos, imports PE, conversor oficial com dados autorais, gitlinks e limites.
- GOW PS2/PS3: contratos específicos e fontes em [implementation-review.json](implementation-review.json), ligados aos logs de kits, políticas e três provas upstream acima.

O estado consolidado é **152 automações implementadas**, **69 sintéticos
atuais aprovados**, **13 históricos** e **70 desconhecidos**. Instalação com
mídia original e primeiro boot têm um relato histórico e 151 desconhecidos
cada; gameplay permanece desconhecido nos 152 projetos. O
[ledger](../../installation-evidence.json) preserva os 137 registros anteriores
e vincula os 15 novos às receitas exatas. A
[matriz desta rodada](catalog-coverage.json) confere os hashes de cada prova.

## Proveniência e preservação

Os arquivos copiados dos testes foram convertidos para UTF-8 sem BOM e LF.
Somente o prefixo do workspace foi substituído por `<WORKSPACE>`.
[evidence-transfer.json](evidence-transfer.json) registra caminho de origem,
encoding, tamanho, hash original e hash da cópia normalizada. Os originais
permanecem no diretório de evidências da rodada.

A [cobertura anterior](../official-scope/coverage-sdk172-20261128.md) foi
arquivada byte a byte, SHA-256
`26df49c91d328931646b64a6ef9e8e54b79cf09457819c493bd836233a657d02`.
As matrizes e provas históricas existentes não foram reescritas.

## Catálogo, validação e empacotamento

Catálogo publicado em
[`f4fd64adc33f0ccf59a5a9b1b8444582699723bb`](https://github.com/brad38/AllFix-Repo/commit/f4fd64adc33f0ccf59a5a9b1b8444582699723bb),
com seis documentos brutos conferidos por GET e
[CI 46191841964 aprovado](https://github.com/brad38/AllFix-Repo/actions/runs/46191841964).
A entrega do commit GetAll, do Desktop e do addon deve ser registrada após
suas respectivas verificações; este relatório não as declara concluídas.

```sh
python -B scripts/validate_recipes.py --strict-lf --require-jsonschema --check-catalog ../catalog-new-games-20261128/catalog.json
python -B scripts/catalog_coverage.py --catalog ../catalog-new-games-20261128/catalog.json --output docs/validations/catalog-additions-20261128/catalog-coverage.json
python -B -m unittest discover -s tests -v
python -B scripts/validate_ci.py
python scripts/package_preview.py <commit-getall> f4fd64adc33f0ccf59a5a9b1b8444582699723bb 1.5.79 <saida.zip> --min-sdk 1.5.73
```

Use o SHA completo do commit GetAll final. O addon continua declarativo;
toolchains específicas são obtidas pelo Desktop conforme o perfil.
