# Importação de mídias Switch no GetAll

As receitas experimentais de Super Mario Odyssey, Link's Awakening, Donkey Kong Bananza e Mario Kart World passam a declarar as opções de mídia reconhecidas pelo Desktop com SDK 1.9.1. Continuam em schema v9 e preservam os mesmos projetos, versões, URLs e arquivos oficiais fixados. O índice registra o SHA-256 das novas receitas e o SDK mínimo. O validador e o schema também conservam as formas históricas.

| Projeto | Seleção da receita |
| --- | --- |
| Super Odyssey PC Recomp v1.0.0 | NSP, XCI ou pasta ExeFS/RomFS do jogo 1.0.0 ou 1.4.1 |
| LAS Recomp v0.6.1 | NSP, XCI ou pasta ExeFS/RomFS do jogo 1.0.0, 1.0.1 ou 1.1.0 |
| DKB Recomp v0.5.1 | NUP ou pasta ExeFS/RomFS do jogo 1.0.0 ou 3.2.0, pelo fluxo existente do kit fixado |
| MKW Recomp v0.1.18 | NUP sem compressão, NX ou pasta ExeFS/RomFS do jogo 1.0.0 ou 1.8.0, com a especificação SM86 local |

TotK mantém seu leitor oficial de NSP, XCI, NSZ e XCZ. Hookshot mantém NUP, NX e pasta extraída para v131072, build e0f3ccfa. Savage Wind continua adiado para a integração completa. A variante MKW CLI retirada pela auditoria permanece desabilitada.

O schema e o validador conferem a identidade, os formatos e os campos declarados. A validação com mídia comercial e o primeiro boot permanecem pendentes. Os comandos de reprodução e os limites estão no [checkpoint do Desktop](https://github.com/brad38/Allfix/blob/codex/switch-media-import/docs/SWITCH-MEDIA-CHECKPOINT.md).
