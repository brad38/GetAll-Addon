# Dragon Ball: evidências GetAddon de 2026-11-28

Pacotes oficiais e implementação dos perfis `tenkaichi3decomp`, `dbz-budokai-3-hd-collection` e `bt3-recomp`. Receitas experimentais, SDK mínimo 1.5.73.

- `integration-audit.json`: IDs, commits, URLs, tamanhos, hashes, rotas e limites.
- `results.json`: resultado consolidado; todos os gates deste escopo passaram.
- `policy.log`: identidade, argumentos, limites e layout.
- `tenkaichi-kit.log`, `budokai3-kit.log`, `bt3-kit.log`: ZIPs reais, parser/recibo/manifesto, mídia inválida, preservação e ordem antes de ferramentas/opções. O log BT3 inclui fallback sem receita GetAll.
- `official-afs.log` e `afs-result.json`: conversor upstream compilado e executado com dados autorais, índice v3, AFL duplicado, bytes exatos, cancelamento e caminhos acentuados.
- `git-hydration.json` e `git-submodules.txt`: todos os 30 gitlinks recursivos, diff limpo e limpeza do metadata temporário curto. A correção evita `$GIT_DIR too big` sem desativar backend.
- `native-imports.json`: imports PE dos executaveis e DLLs reais. Budokai 3 já inclui o runtime Microsoft C++ necessário.

Nenhum arquivo de jogo, arquivo compactado de upstream, binário ou toolchain está anexado nesta pasta. Nenhuma ROM foi baixada; build do jogo, boot e gameplay com mídia comercial não foram executados. A prova do importador não promove receitas a `validated`.
