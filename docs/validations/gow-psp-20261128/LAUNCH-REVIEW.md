# Revisão independente da inicialização — God of War PSP 1.6.0

A revisão cobre os perfis separados de **Chains of Olympus USA
(UCUS98653)** e **Ghost of Sparta USA (UCUS98737)**. Ambos usam o
[launcher oficial v1.6.0](https://github.com/DrummingBird1/gow-psp-recomp/releases/tag/v1.6.0),
com SHA-256 do ZIP
`1826b86d09b5ee6ce80b7828620f5f80660baac1bbe590b3bd9645fb5851ebcb`.
O executável do launcher permanece fixado em
`071f8371dff5cd303db02fc60b22b45cf1481b397796ae39c25a1283f121215b`.

## Fonte examinada

[tools/launcher.pyw da tag v1.6.0](https://github.com/DrummingBird1/gow-psp-recomp/blob/v1.6.0/tools/launcher.pyw)
foi examinado no snapshot da rodada. O arquivo tem 55.848 bytes e SHA-256
`503ff4bd79dad8547e6115f9b76a97af8ad077643b492bc58f4c06290d7c89e3`.
O snapshot, os metadados da release, a árvore upstream e o teste nativo
estão em
`evidence-r18/catalog-additions-20261128/gow-psp`.

O caminho oficial `--play coo|gos` escolhe um executável já compilado,
confere o stamp da versão do runtime, usa a imagem preparada e a mídia
configurada, cria as pastas de saves/logs e inicia o jogo. Ele não exige
uma compilação ou toolchain quando esses arquivos estão presentes.
No launcher empacotado, a identidade do runtime vem do manifesto
incorporado ao próprio EXE.

## Problemas concretos corrigidos

A função upstream `exe_path()` seleciona o executável mais recente
entre as pastas de build portable e MSVC. Antes desta revisão, o Desktop
conferia o runtime portable mas não rejeitava um EXE posterior na pasta
MSVC. Assim, o launcher poderia escolher outro binário após essa
verificação. A inicialização agora admite somente o launcher registrado,
o executável preparado do perfil e suas DLLs registradas na mesma pasta.
Um candidato MSVC alternativo é rejeitado mesmo se constar de um
manifesto de estado alterado.

A função upstream `data_root()` muda sua raiz quando encontra
`GoW_PSP/build/launcher.json`, layout legado diferente da instalação
preparada pelo perfil. A inicialização agora rejeita esse arquivo
conflitante, preservando a raiz `GoW_PSP/GoW_PSP_data`.

A imagem gerada `build/gen/<DISC_ID>_full/image.bin` era conferida
somente por tamanho ao iniciar. Agora seu SHA-256 precisa coincidir com
o registrado na transação. Uma alteração de mesmo tamanho é rejeitada.
O estado concluído também precisa registrar o SHA-256 fixo do pacote.

Os discos ISO/CHD grandes continuam com hash completo conferido na
importação e comparação de tamanho na inicialização, conforme o
tratamento de mídia já adotado pelo fluxo. Esta revisão não afirma que
a checagem de tamanho equivale a repetir o hash completo do disco.

## Testes e limites

O alias `--gow-psp-contracts` contém os testes de pacote/receita,
cancelamento e rejeição de entrada, além de cinco verificações de
prelaunch por título acrescentadas nesta revisão:

- Aceitação dos arquivos registrados no teste isolado.
- Rejeição de imagem gerada adulterada sem mudança de tamanho.
- Rejeição de DLL adicional na pasta do launcher.
- Rejeição de executável alternativo na pasta MSVC.
- Rejeição de configuração legada que altera a raiz de dados.

Essas verificações usam o launcher real pinado e pequenos arquivos
sintéticos identificados como fixtures. Elas não são uma instalação
com mídia original e não executam um jogo.

O preflight nativo separado usa o `--build` oficial com uma mídia
inválida: comprova a extração das fontes, a toolchain e o leitor de
discos, e exige a rejeição dessa entrada. Isso também não comprova
compilação com uma ISO/CHD original, primeiro boot ou jogabilidade.
As duas receitas permanecem `experimental`; os logs da rodada
registram os resultados concretos de cada teste.

## Resultado observado

O alias correto `--gow-psp-contracts` terminou com exit code 0 e
**40 verificacoes aprovadas**, incluindo os dez novos checks de
prelaunch, cinco por titulo. O [log completo](contracts.log) e o
[recibo de execucao](contracts-result.json) preservam os resultados.
Uma chamada inicial usou o nome de alias errado e foi corrigida; seu
log original permanece no diretorio de evidencias da rodada.
Nenhum jogo foi executado por esses checks.
