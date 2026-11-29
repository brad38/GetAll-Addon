# Atualizações do complemento pelas GitHub Releases

## Manifesto da próxima entrega

O GetAll 1.5.81 mantém o ID `allfix.install.universal.preview`,
a capacidade `installation.recipe.remote`, o protocolo 1.0 e o pacote
declarativo com somente `addon.json` e `responses.json`. As receitas continuam
exigindo **SDK mínimo 1.5.73**. O recurso de atualização no card é oferecido
pelo **Desktop com SDK 1.5.74**.

O empacotador passa a incluir este campo opcional no manifesto:

```json
{
  "update": {
    "repository": "brad38/GetAll-Addon",
    "asset_name": "GetAll-Addon-{version}.zip",
    "include_prereleases": true
  }
}
```

O objeto `update` pode ser omitido em manifestos antigos. Quando presente,
declara um repositório GitHub e o nome do ZIP de release; não contém uma URL
arbitrária de download. `include_prereleases` é booleano, com padrão falso
quando omitido. O canal de desenvolvimento declara true para incluir também
releases marcadas como prévia no GitHub.

## Contrato para disponibilizar uma versão

Uma futura publicação de 1.5.81 deve usar:

- Repositório: [brad38/GetAll-Addon](https://github.com/brad38/GetAll-Addon/releases).
- Tag: `v1.5.81`; em geral, `vX.Y.Z`.
- Asset: `GetAll-Addon-1.5.81.zip`; o nome vem do template
  `GetAll-Addon-{version}.zip`, substituindo somente a versão, sem o prefixo v.
- Manifesto: `version` igual a 1.5.81 e ID inalterado
  `allfix.install.universal.preview`.

As versões permanecem `x.y.z`, sem zeros iniciais nem sufixos como
`-beta`. A indicação de prévia pertence à marcação da release no GitHub.
Trocar o ID cria outro complemento e não representa atualização da mesma
instalação. O addon público legado `allfix.install.universal` conserva sua
identidade própria.

A versão 1.5.81 sucede tanto a entrega 1.5.79 dos novos jogos quanto o pacote
local 1.5.80 que ainda apontava para os commits anteriores. O número do pacote
não substitui os pins: `responses.json` deve apontar para o novo commit GetAll
verificado e para o catálogo `f4fd64adc33f0ccf59a5a9b1b8444582699723bb`.

## Reprodução

Depois de verificar o commit GetAll final:

```text
python scripts/package_preview.py <commit-getall-final> f4fd64adc33f0ccf59a5a9b1b8444582699723bb 1.5.81 GetAll-Addon-1.5.81.zip --min-sdk 1.5.73
```

A CLI mantém os quatro argumentos posicionais e a opção `--min-sdk`.
O script exige SHAs completos, índice de desenvolvimento e versões canônicas;
não sobrescreve um ZIP existente. O conteúdo permanece determinístico.

Esta alteração prepara o empacotamento e a descoberta pelo Desktop.
**Nenhuma release 1.5.81 é publicada por esse script ou por esta alteração.**
O botão só poderá oferecer uma versão que esteja disponível nas Releases e
passe pelas verificações de versão, origem, identidade e integridade do host.
