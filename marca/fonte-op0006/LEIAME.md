# Op.0006

Fonte oficial do Opifício, em Regular e Bold, versão 1.001.

Os arquivos prontos ficam em `marca/fonts/`. Para gerá-los de novo depois de mudar um desenho:

```powershell
uv run --with fonttools,brotli,shapely,numpy python gerar.py
```

| Arquivo | O que contém |
| --- | --- |
| `letras.py` | O desenho de cada letra e sinal, e as medidas de cada peso |
| `geometria.py` | Primitivas, arredondamento dos cantos e conversão em curvas |
| `gerar.py` | Acentos, espaçamento, kerning, nomes e gravação dos arquivos |
| `origem/` | Rascunho de 20 letras (Op.0005) e o IBM Plex Mono, de onde vêm os algarismos |

O kerning reproduz o espaço entre as letras do logotipo: escrever "Opifício" com a fonte dá o logotipo.

A licença é a SIL Open Font License 1.1 (`marca/fonts/OFL.txt`). Ela é obrigatória, porque os
algarismos derivam do IBM Plex Mono. O nome da fonte não pode conter "Plex".

Ao publicar uma versão nova, suba `VERSAO` em `gerar.py` e gere o zip de novo
(`public/obras/0006/op0006.zip`, com os quatro arquivos e a licença).
