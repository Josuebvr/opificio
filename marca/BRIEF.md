# Opifício — brief para construir o site

**Para o Claude Code:** este kit é PROVISÓRIO. Use-o para montar o site; várias decisões estão em aberto (listadas no fim). Não invente o que está marcado como "em aberto"; use placeholders óbvios.

## Quem somos
Opifício é um estúdio criativo brasileiro (antes VRM / Villa Rios Marketing; essa marca antiga NÃO aparece em lugar nenhum do site). Hoje é uma pessoa, mas a voz é **"nós"**. Prioridade de negócio: **software sob medida** (principal), **impressão 3D** e **dispositivos eletrônicos com software próprio**. Público: pequenas empresas e consumidores finais, Brasil primeiro. Idioma: português do Brasil.

A mensagem central que o visitante deve sentir: *"não importa o que você queira, nós conseguimos fazer"* — o estúdio faz sob medida.

## Nome
**Opifício**, sempre com acento no que é visível (logotipo, títulos). Em URL, e-mail e nomes de arquivo: `opificio`. Nunca escrever "Opificio" sem acento em texto visível (confunde com a marca italiana). Origem: latim *opificium* (oficina, obra), de *opus* + *facere*.

## Tom
Tecnológico, erudito, bem-humorado, claro. Referências de sobriedade: IBM e Anthropic. Frases curtas e precisas, sem jargão de agência, sem "soluções inovadoras". Pode haver uma ironia leve; não pode haver exagero de promessa.

## Ideia visual central: o número de obra
Cada trabalho entregue recebe um **número de obra** ("Op. 0001"), como um compositor numera suas obras. Isso aparece no monograma (**Op.** + número em cobre) e deve reaparecer no site (ex.: cada projeto do portfólio com seu "Op. 00NN", rodapé, favicon/monograma). É o elemento mais próprio da marca; use-o com parcimônia e consistência.

## Identidade
- **Cores:** tinta `#14110F`, papel `#F4F0E8` (fundo padrão, claro), cobre `#B4552D` (acento; `#E08A62` no escuro). Cobre sobre papel só em texto grande ou detalhes (contraste 4,32:1). Tinta sobre papel: 16,5:1.
- **Modo escuro:** tinta de fundo, papel de texto, cobre claro de acento. Suportar os dois (`css/tokens.css`).
- **Fonte própria `Op.0005`** (`fonts/`, Regular e Bold, monoespaçada serifada): tem só 20 glifos (`O o c p i í f .` e `0–9`). Use **apenas** para o logotipo em texto vivo e para números de obra. Nunca para parágrafos nem títulos gerais (faltam letras).
- **Texto do site (provisório, não é decisão final):** IBM Plex Serif para títulos, Plex Sans para corpo, Plex Mono para detalhes técnicos; combina com os algarismos da Op.0005, que derivam do Plex Mono. Carregar do Google Fonts ou local.
- **Estética:** papel e tinta, muito espaço em branco, filetes finos (`--rule`), cobre usado com economia (um ponto de cor por tela). Nada de gradientes, ilustrações genéricas de IA ou mockups de laptop flutuando.

## Logotipo (`logo/`)
Arquivos SVG: `op0005-{regular|bold}-{logotipo|monograma}-{positivo|negativo|cobre|gravacao}.svg`.
- `positivo`: tinta no papel · `negativo`: papel na tinta · `cobre`: variante com número em cobre · `gravacao`: para laser/gravação, não usar no site.
- **Atenção:** os SVGs trazem um retângulo de fundo embutido. Para usar sobre outros fundos, remova o `<rect>` de fundo ou envolva em contêiner com a mesma cor.
- Para o cabeçalho, prefira o logotipo Regular. Bold para tamanhos pequenos (favicon, avatar).
- Favicon: gerar a partir do monograma (Op.) ou, mais simples, de um círculo/anel cobre; a decidir.
- `logo/futuro-anel/`: família do anel (um "O" com marca interna por selo). **Não usar agora**; fica para o futuro.

## Selos (linhas de trabalho) — propostos, não finais
Codex (software) · Forma (impressão 3D) · Machina (dispositivos eletrônicos) · Verbum (escrita) · Materia (couro, madeira) · Pictura (pintura) · Signum (design, marketing).
Na primeira versão do site, mostrar só **Codex, Forma e Machina** em destaque; os demais como "também fazemos", sem páginas próprias.

## Slogan
Principal provisório: **"Engenho e arte"** (Camões, *Os Lusíadas*, I, 2). Alternativa: **"Do ofício à obra"**. Status: em avaliação; use o principal e deixe fácil de trocar (uma variável/constante).

## Estrutura sugerida (ajuste livre)
1. Início: nome, slogan, uma frase do que fazemos, três portas (Codex, Forma, Machina).
2. Obras (portfólio): cada item com número de obra "Op. 00NN"; começar com placeholders claros.
3. Estúdio: quem somos (em "nós"), como trabalhamos, de onde vem o nome.
4. Contato: formulário simples + e-mail; sem dados inventados.

## Em aberto (não inventar)
- Manifesto e textos finais de cada seção; slogan definitivo.
- Seus selos: latim puro ou latim + descritivo em português.
- Domínio (`opificio.com.br` e `opifício.com.br` estavam livres no Registro.br; ainda não registrados), e-mail, redes sociais.
- Portfólio real, depoimentos, preços: **não inventar**; usar placeholders.
- Fonte Op.0005 é rascunho (contornos poligonais, sem kerning). Os algarismos derivam do IBM Plex Mono sob SIL OFL 1.1; mantenha `fonts/OFL-IBMPlexMono.txt` junto da fonte e não use "Plex" no nome dela.
- Marca ainda não depositada no INPI; empresa passando de VRM para Opifício (CNPJ/nome fantasia a definir).

## Arquivos
`css/tokens.css` (variáveis e @font-face) · `brand.json` · `fonts/` · `logo/` · `previews/` (pranchas PNG para consulta visual).
