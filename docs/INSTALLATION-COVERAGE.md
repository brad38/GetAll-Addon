# Cobertura de instalação e elegibilidade — SDK 1.5.73 / 28/11/2026

O catálogo contém **122 jogos e 152 projetos elegíveis**. A rodada acrescenta
15 projetos aos 137 anteriores, mantendo os 11 IDs excluídos no registro de
reavaliação. Os contratos aposentados e as receitas desativadas continuam
preservados.

A prévia desta rodada é **1.5.79**, com **SDK mínimo 1.5.73**. O catálogo foi
publicado no commit
[`f4fd64adc33f0ccf59a5a9b1b8444582699723bb`](https://github.com/brad38/AllFix-Repo/commit/f4fd64adc33f0ccf59a5a9b1b8444582699723bb):
os seis documentos brutos foram conferidos por GET e o
[CI Catalog 46191841964](https://github.com/brad38/AllFix-Repo/actions/runs/46191841964)
passou. Este documento registra a revisão local GetAll/SDK; não declara
concluídos o commit final GetAll, o envio do Desktop ou a distribuição do addon.

## Receitas e projetos

O índice contém **162 receitas: 151 experimentais, uma validada histórica
e 10 desativadas**. São **152 receitas ativas para 152 projetos**, com
automação implementada. Isso mede contratos disponíveis e implementação;
não equivale a 152 instalações ou primeiros boots testados.

As dez receitas desativadas continuam correspondendo a cinco IDs arquivados
(GGA64, Burnout 3, o agregado Sonic 1 Forever/Sonic 2 Absolute, Dr. Mario 64 base
e Metaforce) e cinco variantes antigas que têm outra receita ativa no mesmo
projeto (SM64Plus, SSX, CTR, MKW e VandalHearts v2.1.0). Nenhum deles foi
reativado por esta rodada.

Há **49 projetos ativos com perfis fechados schema 9**. O campo legado
`preparation_only` da matriz significa `uses_closed_preparation_profiles`;
não significa que a automação esteja incompleta.

## Quinze novas integrações

| Família | Projetos | Contrato e limite principal |
| --- | ---: | --- |
| God of War PS2/PS3 | 6 | Vnnc1, Tobiichi, God of War Otavix, Ascension Otavix, Ascension bc160201983 e Gow2HD. Procedimentos oficiais, mídia específica e dependências dos autores; quatro usam fonte fixada por commit. |
| God of War PSP | 2 | Chains of Olympus USA UCUS98653 e Ghost of Sparta USA UCUS98737. Launcher v1.6.0, ferramentas fixadas, build oficial e dados separados por edição. |
| Dragon Ball | 3 | Tenkaichi3Decomp, BT3-Recomp e Budokai 3 HD. Importadores e conversores oficiais; BT3-Recomp utiliza fonte fixada e ClangCL. |
| Naruto | 4 | Rise of a Ninja, Broken Bond, Storm Generations e Clash of Ninja 2. Identidade oficial da mídia; Microsoft privado nos dois primeiros; gerador/toolchain oficiais no Clash. |

As 15 receitas são `experimental` e exigem SDK 1.5.73. Os cinco novos
downloads de fontes também resolvem o mesmo perfil fechado quando a receita
remota não está disponível; o recibo completo é validado antes da preparação.
Isso preserva as rotas oficiais e evita o caminho legado de compilação genérica.

Storm Generations conserva a ação publicada pelo launcher fechado:
na primeira abertura, **ESCOLHER PASTA → game → JOGAR**. Não foi inventado
um argumento ou arquivo de configuração para substituir essa seleção.
As demais escolhas de renderer, recursos, otimização, saves e configuração
seguem os procedimentos dos projetos.

A [revisão de implementação](validations/catalog-additions-20261128/implementation-review.json)
vincula cada projeto à tag, aos bytes da receita e às fontes revisadas.
A [documentação da rodada](validations/catalog-additions-20261128/README.md)
detalha os testes e aponta as provas de cada família.

## Seis dimensões independentes

| Dimensão | Resultado registrado | Alcance da evidência |
| --- | ---: | --- |
| Upstream funcional | 152 com evidência no catálogo | Evidência externa dos projetos; não é execução local GetAll. |
| Automação implementada | 152 implementadas; 0 parciais; 0 bloqueadas | Perfis, preparação, validação, publicação do resultado e lançamento revisados. |
| Validação sintética | 69 atuais passaram; 13 históricos; 0 falhas atuais; 70 desconhecidos | Pacotes reais, recusas, ferramentas e fixtures atribuídas a receitas específicas. |
| Instalação com mídia original | 1 relato histórico; 151 desconhecidas | SM64 Coop Deluxe v1.5.1; sem nova reprodução nesta rodada. |
| Primeiro boot pelo GetAll | 1 relato histórico; 151 desconhecidos | O mesmo relato anterior; sem novo primeiro boot. |
| Gameplay pelo GetAll | 152 desconhecidos | Nenhuma sessão local de gameplay acrescentada. |

Nesta rodada houve **zero instalação com mídia original, zero compilação de
jogo com essa mídia, zero primeiro boot e zero sessão de gameplay**.
A compilação/execução de conversores e ferramentas com fixtures autorais
pertence somente à dimensão sintética.

A única receita `validated` permanece SM64 Coop Deluxe v1.5.1, SHA-256
`54fb8ac09863fc500b532244070e9cbe5bc4a81aaff66530b4e711b97fb2a2f3`.
Seu relato na [auditoria de 22/11](AUDITORIA-CATALOGO-2026-11-22.md) continua
histórico e não foi reaprovado por estes testes.

## Resultados integrados

A regressão C# terminou com exit code 0 e **2.525 linhas de verificações
`PASS`**. O parser Desktop conferiu **162/162 receitas**, sem falhas.
Passaram **86 testes Python GetAll** e **18 testes do catálogo**. O build
do harness após o fallback terminou sem erros nem avisos.

Os testes específicos incluem os seis kits GOW, quatro fontes GOW com/sem
receita remota e recibos redirecionados rejeitados; três contratos upstream
GOW; 40 checks PSP e seu preflight nativo; os três pacotes Dragon Ball,
conversão AFS autoral e gitlinks; e 28 checks de kits Naruto, oito de
ferramentas Clash e três do runtime Microsoft, além das políticas e
verificações de identidade registradas nos logs.

Esses resultados não são somados como instalações nem sessões de jogo.
Os [logs e recibos](validations/catalog-additions-20261128/README.md)
delimitam cada operação observada.

## Matriz, preservação e reprodução

O [ledger](installation-evidence.json) preserva os 137 registros anteriores
e acrescenta 15 registros vinculados à tag e ao SHA-256 exatos das receitas.
Evidência positiva que não corresponde a uma receita ativa passa a histórica
na [matriz atual](validations/catalog-additions-20261128/catalog-coverage.json).

A [cobertura SDK 1.5.72](validations/official-scope/coverage-sdk172-20261128.md)
foi arquivada byte a byte antes desta atualização. A matriz e as provas
históricas em `validations/official-scope/` permanecem intactas. Os novos
logs foram copiados em UTF-8/LF com o caminho local substituído por
`<WORKSPACE>`; os hashes originais e normalizados constam em
[evidence-transfer.json](validations/catalog-additions-20261128/evidence-transfer.json).

```sh
python -B scripts/validate_recipes.py --strict-lf --require-jsonschema --check-catalog ../catalog-new-games-20261128/catalog.json
python -B scripts/catalog_coverage.py --catalog ../catalog-new-games-20261128/catalog.json --output docs/validations/catalog-additions-20261128/catalog-coverage.json
python -B -m unittest discover -s tests -v
python -B scripts/validate_ci.py
python scripts/package_preview.py <commit-getall> f4fd64adc33f0ccf59a5a9b1b8444582699723bb 1.5.79 <saida.zip> --min-sdk 1.5.73
```

O empacotamento requer o commit GetAll final verificado. `main_comparison:
not_requested` significa que a matriz não comparou nem alterou a branch
pública. O monitor de releases continua sem promover receitas automaticamente.
