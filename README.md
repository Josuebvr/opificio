# Opifício

Site do Opifício, feito com [Astro](https://astro.build) e publicado no GitHub Pages:
**https://josuebvr.github.io/opificio/**

Versão provisória: as obras 0003 a 0005 ainda estão em aberto
(ver `marca/BRIEF.md`). O que falta aparece no site entre colchetes e sublinhado tracejado.

## Rodar no computador

```powershell
pnpm install
pnpm dev        # http://localhost:4321/opificio/
```

`pnpm build` gera o site em `dist/`; `pnpm preview` serve esse resultado.

## Onde mudar o quê

| O quê | Onde |
| --- | --- |
| Lema (slogan) | `marca/brand.json` → `slogan.principal` |
| WhatsApp (o contato do site é só por ele) | `src/config.ts` → `CONTATO` |
| Equipe (página Estúdio) | `src/config.ts` → `EQUIPE` |
| Selos (Codex, Forma, Machina...) e se mostram o descritivo | `src/config.ts` |
| Obras do portfólio | `src/data/obras.ts` (Op. 0001, Op. 0002 e Op. 0006; 0003 a 0005 a cadastrar) |
| Cores e fontes | `marca/css/tokens.css` (tons extras do tema escuro em `src/styles/global.css`) |
| Páginas | `src/pages/` (a Op. 0002 tem página própria em `obras/0002/`) |
| Robô em 3D | `src/components/Giro360.astro` e `src/lib/modelo3d.ts`; modelo e arquivos em `public/obras/0002/` |

O número da "próxima obra" na página inicial é calculado sozinho: maior número publicado + 1
(os exemplos não contam).

O favicon (`public/favicon-op0006.svg`) é "Op." sobre "06", com fundo transparente e cores próprias para o tema escuro (o "0006" inteiro fica ilegível em 16 px). Se trocar o arquivo, suba o `?v=` em `src/layouts/Base.astro` para o navegador não usar o antigo em cache.

## Marca

`marca/` guarda o kit de identidade: BRIEF, logotipos SVG, a fonte Op.0005 e as pranchas.
Os monogramas `marca/logo/op0006-*` foram gerados a partir dos da Op.0005, trocando só o número
pelos algarismos da própria fonte, na mesma posição e tamanho.
No site, o logotipo e os números de obra são texto vivo na Op.0005; o espaçamento de cada letra
foi medido nos SVGs do kit (`src/components/Logotipo.astro` e `Monograma.astro`).

Os algarismos da Op.0005 derivam do IBM Plex Mono (SIL OFL 1.1). A licença acompanha a fonte
em `marca/fonts/` e no site publicado (`public/_astro/OFL-IBMPlexMono.txt` vai para a mesma
pasta dos arquivos de fonte).

## Publicação

Cada push na `main` dispara `.github/workflows/pages.yml`, que gera o site e publica no Pages.
Com domínio próprio, troque `site` e `base` em `astro.config.mjs` e configure o domínio em
Settings → Pages.
