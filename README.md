# GetAll-Addon — receitas oficiais para AllFix

Repositório público de **receitas declarativas** para o motor nativo do AllFix. Não contém ROMs, arquivos comerciais ou instaladores executáveis.

- `index.json`: índice de receitas (formato independente, versão 1).
- `recipes/`: receitas versionadas por jogo, projeto e release.
- `schemas/`: contratos JSON Schema do índice e das receitas.
- `addons/allfix.install.universal/`: documentos do addon declarativo universal.
- `docs/`: política de confiança, atualização, migração e rollback.

## Escopo revisado em 28/11/2026

O GetAll automatiza **procedimentos oficiais** de projetos com gameplay
comprovado no upstream. O catálogo desta revisão contém **122 jogos e
152 projetos elegíveis**; os 11 IDs anteriormente excluídos permanecem no
registro de reavaliação. O índice contém **162 receitas: 151 experimentais,
uma validada histórica e 10 desativadas**. Há uma receita ativa e uma rota
de automação implementada para cada um dos 152 projetos.

A rodada acrescenta **15 integrações**: seis projetos God of War de PS2/PS3,
duas edições God of War PSP, três Dragon Ball e quatro Naruto. As novas
receitas exigem **SDK 1.5.73** e seguem experimentais. Pacotes, mídia admitida,
fontes, dependências, preparação, recuperação e lançamento estão vinculados
a contratos oficiais específicos.

A [cobertura em seis dimensões](docs/INSTALLATION-COVERAGE.md) registra
**69 resultados sintéticos atuais aprovados, 13 históricos e 70 desconhecidos**.
Instalação com mídia original e primeiro boot mantêm um relato histórico
cada; gameplay pelo GetAll permanece desconhecido nos 152 projetos.
Nesta rodada não houve instalação com mídia original, compilação de jogo
com essa mídia, primeiro boot ou sessão de gameplay.

A [revisão e as evidências desta rodada](docs/validations/catalog-additions-20261128/README.md)
registram os testes de pacotes reais, ferramentas oficiais e fixtures.
Os [contratos restaurados anteriormente](docs/OFFICIAL-CONTRACT-RESTORATION-20261128.md)
continuam preservados; nenhum perfil aposentado foi reativado.

As métricas de rodadas antigas abaixo são históricas. Não existe meta
obrigatória de manter 148 IDs.

## Canal público — GetAll-Addon

O índice desta branch foi preparado para o canal público, com 162 receitas (151 experimentais, uma validação histórica e 10 desativadas). O pacote declarativo público 1.5.81 mantém o ID `allfix.install.universal`, consulta `main` e requer SDK 1.5.73. Sua distribuição como release depende da validação e publicação do ZIP. O pacote legado v1.0.0 continua disponível e consulta o mesmo índice; receitas incompatíveis com o SDK são bloqueadas pelo Desktop. Não há promoção automática de receitas experimentais para validated.

## GetAll-Addon v1.0.0 — pacote legado e instruções de uso

**Download oficial:** [GetAll-Addon.zip (Release v1.0.0)](https://github.com/brad38/GetAll-Addon/releases/tag/v1.0.0)

- **Instalação:** baixe o arquivo original `GetAll-Addon.zip`, abra o AllFix e entre em **Loja de Jogos → Complementos → Adicionar complemento**. Selecione o ZIP e confira o hash apresentado antes de confirmar.
- **Ativação:** abra **Gerenciar** no card do complemento `allfix.install.universal` e ative-o. O host consulta o índice de receitas remotas automaticamente quando necessário.
- **Atualização do complemento:** baixe o ZIP de uma nova Release, mantenha o ID `allfix.install.universal` e importe a versão superior pelo mesmo gerenciador. O AllFix confere a integridade e mantém a ativação, quando aplicável. **Novas receitas** podem ser publicadas no índice sem atualizar o complemento.
- **Reversão:** para suspender as receitas remotas, desative o complemento no gerenciador. Caso também use o addon antigo `allfix.install.sm64coopdx`, reative-o para usar sua receita local; receitas locais válidas têm precedência sobre remotas. Não é necessário remover jogos nem dados do usuário.
- **Integridade do pacote original v1.0.0 (SHA-256):** `3D99BAF35515DE6E2DB6DE16CD6A3D4AF071508F5201DC95DD75BBD7CF6DB0C4`. O ZIP não contém DLLs, executáveis nem ROMs.

As versões de SDK e protocolo são independentes: o addon v1.0.0 utiliza a API declarativa `1.0` e a capacidade `installation.recipe.remote`, disponível desde o SDK `1.1`. O SDK `1.2.0` acrescenta o contrato de receitas v4 sem exigir alteração do ZIP universal.

## Canal de desenvolvimento

A próxima entrega preparada é **GetAll 1.5.81**, mantendo o ID
`allfix.install.universal.preview` e o **SDK mínimo 1.5.73** das receitas.
O botão de atualização no card do complemento requer o Desktop com
**SDK 1.5.74**. Essa diferença não aumenta o requisito das receitas existentes.

O empacotador acrescenta a origem de atualização nas GitHub Releases ao
manifesto, preservando o pacote declarativo com apenas dois JSONs e os commits
imutáveis de receitas e catálogo. A versão 1.5.81 está em preparação; esta
alteração **não publica uma release nem afirma que ela já esteja disponível**.

Depois de verificar o novo commit GetAll, gere o arquivo com o nome esperado:

```text
python scripts/package_preview.py <commit-getall-final> f4fd64adc33f0ccf59a5a9b1b8444582699723bb 1.5.81 GetAll-Addon-1.5.81.zip --min-sdk 1.5.73
```

O [contrato de atualização do complemento](docs/ADDON-RELEASE-UPDATES.md)
documenta a tag, o asset e a identidade necessários para a descoberta pelo
Desktop. A [rodada anterior de novos jogos](docs/validations/catalog-additions-20261128/README.md)
preserva os contratos e os testes das 15 integrações entregues em 1.5.79.
[PREVIEW-SDK170.md](docs/PREVIEW-SDK170.md) preserva aquela rodada histórica.

Use commits publicados de `GetAll-Addon` e `AllFix-Repo` com SHAs completos. Valide o índice contra o mesmo catálogo antes de gerar o ZIP. A instalação do complemento não ativa o canal automaticamente. Ao ativá-lo em **Gerenciar**, a Loja usa os três documentos do SHA curado e identifica as receitas de desenvolvimento. Ao desativá-lo, volta a consultar a `main`. Para atualizar o complemento, aumente a versão e use novos SHAs. O índice pode exigir `min_sdk_version` por receita. O All-Fix mostra o requisito e bloqueia a receita quando o SDK é mais antigo.

Os commits de desenvolvimento usam `channel: "preview"`. O índice público usa `channel: "public"` (ou omite o campo no formato legado). A origem pública rejeita um índice marcado como preview.

## Adicionar uma nova receita

1. Confirme `game_id`, `project_id`, `repository` e a elegibilidade funcional no catálogo e nos registros do mesmo commit do canal escolhido. Leia as evidências de gameplay e o procedimento oficial.
2. Consulte as instruções oficiais de uma tag específica; crie a receita conforme o schema suportado pelo SDK, sem scripts ou execução arbitrária.
3. Valide JSON, operações, caminhos e fidelidade ao procedimento oficial. Registre separadamente cada dimensão de execução. `validated` exige a validação funcional apropriada com mídia original; schema, build e fixture não bastam.
4. Grave a receita em `recipes/<jogo>/<projeto>/<tag>.json`; compute SHA-256 sobre os **bytes UTF-8 publicados**.
5. Acrescente a entrada ao `index.json` no **mesmo commit** da receita e revise o hash. Nenhuma recompilação do aplicativo é necessária para receitas compatíveis.
6. Suspenda contratos problemáticos com `disabled`, motivo, data e referência de auditoria. Preserve a receita e a proveniência; uma atualização upstream não pode reativá-la automaticamente.

Versões independentes: `index_format_version` (índice), `schema_version` (receita) e `manifest.version` (addon).

## Segurança

A origem pública usa a referência pública do repositório oficial. O canal de
prévia usa um SHA completo de `brad38/GetAll-Addon` e o SHA do catálogo declarado
no complemento, com as barreiras de canal e fidelidade do SDK atual. O acesso
usa HTTPS; o índice não pode definir origens de receitas arbitrárias; caminhos de receitas são relativos a `recipes/` e seguem um formato restrito. O host valida o SHA-256, os metadados, o schema, o conjunto de operações e a segurança de caminhos **antes** de executar a receita, e mantém cache local seguro.

**Limitação do modelo de confiança:** um SHA-256 armazenado no mesmo índice comprova consistência, não é uma assinatura independente. A autoridade vem da propriedade e do controle do repositório GitHub fixado; o comprometimento da conta ou da branch pode publicar dados maliciosos. Exija MFA, revisão por pull requests, proteção de branch e privilégios mínimos. Assinaturas digitais independentes ficam para uma evolução posterior.

## Compatibilidade e migração

Addons locais existentes mantêm precedência sobre receitas remotas para a mesma release. Para testar a fonte remota do SM64 Coop Deluxe v1.5.1, desative temporariamente `allfix.install.sm64coopdx` e ative `allfix.install.universal`. Para voltar, reative o addon local e desative o universal. Nenhum arquivo do addon antigo precisa ser removido.

O addon universal é declarativo, sem DLL, executável ou runtime.

## Cobertura do catálogo — auditoria de novembro de 2026

A análise integral de [87 jogos e 119 projetos](docs/AUDITORIA-CATALOGO-2026-11-22.md) classifica o suporte como **A (compatível estruturalmente), B (parcial), C (fora do SDK atual) ou D (informações insuficientes)**. A classificação A não substitui o teste funcional.

- [Matriz completa dos projetos e Releases](docs/AUDITORIA-CATALOGO-2026-11-22.md)
- [Capacidades genéricas pendentes para o Codex](docs/CAPACIDADES-PENDENTES-2026-11-22.md)
- [GoldenEye 007 PC Port v0.5.0 — validação estática e pendências](docs/GOLDENEYE-V0.5.0-VALIDACAO.md)
- [Rodada SDK 1.2.0: contratos v4, testes integrados e bloqueios concretos](docs/RODADA-SDK-1.2.0-2026-11-23.md)

**Índice histórico dessa rodada:** 14 receitas — SM64 Coop Deluxe v1.5.1 segue `validated` e as outras 13 permanecem `experimental` (não descobertas automaticamente pelo host). Com o SDK 1.2.0, a receita experimental GoldenEye v0.5.0 passou a exigir também `libstdc++-6.dll`; ainda não foi homologada com ROM legítima. O ZIP universal v1.0.0 foi preservado.

## Rodada 11B — integracao SDK 1.4.1 (proposta em PR)

A branch feat/round-11b-sdk141-severed-chains propoe **92 receitas para 119 projetos** (70 v3, 17 v5, 1 v6, 3 v7 e 1 v8), mantendo **1 validated e 91 experimental**. Na main apos PR #10 permanecem 91 receitas; nenhuma release ou merge ocorre automaticamente.

A nova receita experimental de Severed Chains release-3.0.0 declara Java25, classe principal legend.game.MainWindows e 96 JARs locais oficiais com perfil fechado de opcoes JVM. Os arquivos dos discos originais nao sao fornecidos; o preparo de isos/ continua manual e nao ha primeiro boot comprovado. O SDK 1.4.1 usado para validacao e local, nao e release publica.

- [Relatorio e evidencias SDK 1.4.1](docs/RODADA-11B-SDK141-2026-11-23.md)
- [Contrato v8](docs/sdk141-instalacao-v8.md)
- [Checkpoint](docs/CHECKPOINT.md)
- [Limpeza](docs/LIMPEZA-RODADA-11B.md)
