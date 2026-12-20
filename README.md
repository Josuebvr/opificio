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
| Obras do portfólio | `src/data/obras.ts` (0003 e 0005 a cadastrar) |
| Carrossel da página inicial | `src/components/Carrossel.astro`; mostra toda obra que tem capa |
| Capas das obras, cartões de compartilhamento e ícone do celular | `marca/capas/gerar.py` |
| Cores e fontes | `marca/css/tokens.css` (tons extras do tema escuro em `src/styles/global.css`) |
| Páginas | `src/pages/` (as Op. 0002, 0004 e 0006 têm página própria em `obras/`) |
| Robô em 3D | `src/components/Giro360.astro` e `src/lib/modelo3d.ts`; modelo e arquivos em `public/obras/0002/` |

O número da "próxima obra" na página inicial é calculado sozinho: maior número publicado + 1
(os exemplos não contam).

O favicon (`public/favicon-op0007.svg`) é "Op." sobre "07", o número do site, com fundo transparente e cores próprias para o tema escuro (o "0007" inteiro fica ilegível em 16 px). Se trocar o arquivo, suba o `?v=` em `src/layouts/Base.astro` para o navegador não usar o antigo em cache.

## Marca

`marca/` guarda o kit de identidade: BRIEF, logotipos SVG, a fonte Op.0006 e as pranchas do rascunho.
Os monogramas `marca/logo/op0006-*` foram gerados a partir dos da Op.0005, trocando só o número
pelos algarismos da própria fonte, na mesma posição e tamanho.

A **Op.0006** é a fonte oficial e está registrada como a obra Op. 0006. No site, compõe todo o
texto (variáveis `--font-*` em `marca/css/tokens.css`). Os arquivos
prontos ficam em `marca/fonts/`; o código que os gera e as instruções, em `marca/fonte-op0006/`.

Os algarismos derivam do IBM Plex Mono, e por isso a fonte segue a SIL OFL 1.1. A licença acompanha a
fonte em `marca/fonts/OFL.txt`, no zip para baixar e na pasta dos arquivos publicados (`public/_astro/OFL.txt`).

## Publicação

Cada push na `main` dispara `.github/workflows/pages.yml`, que gera o site e publica no Pages.
Com domínio próprio, troque `site` e `base` em `astro.config.mjs` e configure o domínio em
Settings → Pages.
