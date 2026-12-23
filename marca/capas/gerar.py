"""
Gera as imagens das obras e os ícones do site:
  src/obras/<número>/capa.webp   capa 3:2, usada no carrossel e no catálogo
  public/cartoes/*.jpg           cartão 1200x630 que aparece ao compartilhar um link
  public/icone-*.png             ícone para a tela inicial do celular (Op. 07)

Uso, dentro desta pasta (precisa do Chrome instalado e de internet, para fotografar os sites):
  uv run --with playwright,pillow python gerar.py            # tudo
  uv run --with playwright,pillow python gerar.py 0002 0004  # só as capas e os cartões destas obras

Obra nova: acrescente o título em OBRAS e a composição em capa() (e, se quiser outro recorte no cartão, em quadro()).
"""
import base64
import io
import sys
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parents[2]
SITE = 'https://josuebvr.github.io/opificio/'
PAPEL, TINTA, COBRE, PAINEL = '#F4F0E8', '#14110F', '#A34A25', '#DED6C8'

# A inicial como era quando o site recebeu o seu número.
NUMERO_DO_SITE = "document.querySelectorAll('.monograma-n').forEach(e => e.textContent = '0007')"

OBRAS = {
    '0001': 'O portfólio de Nicoly Cristine',
    '0002': 'O Robô de Sumô',
    '0003': 'Companheiro de Bolso',
    '0004': 'Lubrisound',
    '0005': 'Adegator',
    '0006': 'A fonte do Opifício',
    '0007': 'O site do Opifício',
    '0009': 'Nicoleção',
}


def dados(conteudo: bytes, tipo: str) -> str:
    return f'data:{tipo};base64,{base64.b64encode(conteudo).decode()}'


def arquivo(caminho: str) -> str:
    tipos = {'.png': 'image/png', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml', '.woff2': 'font/woff2'}
    p = RAIZ / caminho
    return dados(p.read_bytes(), tipos[p.suffix])


BASE = f'''<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:Op;font-weight:400;src:url({arquivo('marca/fonts/Op0006-Regular.woff2')})}}
@font-face{{font-family:Op;font-weight:700;src:url({arquivo('marca/fonts/Op0006-Bold.woff2')})}}
*{{box-sizing:border-box;margin:0}}
body{{font-family:Op;color:{TINTA};background:{PAPEL};overflow:hidden;height:100vh;position:relative}}
.abs{{position:absolute}}
</style>'''


def fotografar(nav, html=None, url=None, l=1200, a=800, escala=1, antes=None, transparente=False) -> bytes:
    pagina = nav.new_page(viewport={'width': l, 'height': a}, device_scale_factor=escala)
    if url:
        pagina.goto(url, wait_until='networkidle')
    else:
        pagina.set_content(BASE + html)
    pagina.evaluate('document.fonts.ready')
    if antes:
        pagina.evaluate(antes)
    pagina.wait_for_timeout(600)
    png = pagina.screenshot(omit_background=transparente)
    pagina.close()
    return png


def capa(nav, n: str) -> bytes:
    if n == '0001':
        return fotografar(nav, url='https://nicolycjorge.github.io/portifolio/')
    if n == '0002':
        robo = arquivo('public/obras/0002/giro/00.webp')
        return fotografar(nav, f'<body style="background:{PAINEL}"><img class="abs" src="{robo}" style="width:1380px;left:-105px;top:52px">')
    if n == '0003':
        caixa = arquivo('public/obras/0003/giro/00.webp')
        return fotografar(nav, f'<body style="background:{PAINEL}"><img class="abs" src="{caixa}" style="width:1800px;left:-315px;top:-88px">')
    if n == '0004':
        tela = lambda nome, x, y: (
            f'<img class="abs" src="{arquivo(f"src/obras/0004/{nome}.webp")}" '
            f'style="width:330px;left:{x}px;top:{y}px;border-radius:26px">')
        return fotografar(nav, '<body style="background:#DCE3EA">' + tela('inicial', 70, 150) + tela('plano', 435, 60) + tela('falado', 800, 150))
    if n == '0005':
        tela = lambda nome, x, y: (
            f'<img class="abs" src="{arquivo(f"src/obras/0005/{nome}.png")}" '
            f'style="width:330px;left:{x}px;top:{y}px;border-radius:26px">')
        return fotografar(nav, '<body style="background:#3A1620">' + tela('inicial', 70, 150) + tela('recomendacao', 435, 60) + tela('sorteio', 800, 150))
    if n == '0006':
        return fotografar(nav, f'''<body style="background:{TINTA};color:{PAPEL}">
          <div class="abs" style="left:66px;top:34px;font-size:520px;line-height:1">Ag</div>
          <div class="abs" style="left:800px;top:128px;font-size:132px;line-height:1.14;font-weight:700">çã éô<br>&amp;?</div>
          <div class="abs" style="left:76px;top:634px;font-size:57px;line-height:1.12;white-space:nowrap">
            ABCDEFGHIJKLMNOPQRSTUVWXYZ<br><span style="color:#E08A62">0123456789</span></div>''')
    if n == '0007':
        inicial = dados(fotografar(nav, url=SITE, l=1280, a=800, antes=NUMERO_DO_SITE), 'image/png')
        celular = dados(fotografar(nav, url=SITE + 'obras/0002/', l=390, a=800, escala=2), 'image/png')
        return fotografar(nav, f'''<body style="background:{COBRE}">
          <img class="abs" src="{inicial}" style="width:960px;left:72px;top:100px">
          <img class="abs" src="{celular}" style="width:270px;left:858px;top:196px;border-radius:18px;border:8px solid {TINTA}">''')
    if n == '0009':
        tela = lambda nome, x, y: (
            f'<img class="abs" src="{arquivo(f"src/obras/0009/{nome}.png")}" '
            f'style="width:330px;left:{x}px;top:{y}px;border-radius:26px">')
        return fotografar(nav, '<body style="background:#17569B">' + tela('inicio', 70, 150) + tela('ficha', 435, 60) + tela('referencias', 800, 150))
    raise SystemExit(f'Obra {n} sem composição em capa().')


def quadro(nav, n: str, capa_pronta: bytes) -> str:
    """A parte direita do cartão, quase quadrada: três obras pedem um enquadramento próprio."""
    medidas = {'l': 660, 'a': 616}
    if n == '0001':
        png = fotografar(nav, url='https://nicolycjorge.github.io/portifolio/', l=990, a=924,
                         antes="document.querySelector('header')?.remove()")
    elif n == '0002':
        robo = arquivo('public/obras/0002/giro/00.webp')
        png = fotografar(nav, f'<body style="background:{PAINEL}"><img class="abs" src="{robo}" style="width:880px;left:-112px;top:88px">', **medidas)
    elif n == '0003':
        caixa = arquivo('public/obras/0003/giro/00.webp')
        png = fotografar(nav, f'<body style="background:{PAINEL}"><img class="abs" src="{caixa}" style="width:960px;left:-200px;top:44px">', **medidas)
    elif n == '0006':
        png = fotografar(nav, f'''<body style="background:{TINTA};color:{PAPEL}">
          <div class="abs" style="left:44px;top:-18px;font-size:470px;line-height:1">Ag</div>
          <div class="abs" style="left:50px;top:486px;font-size:88px;line-height:1;color:#E08A62">0123456789</div>''', **medidas)
    elif n == '0007':
        telas = [dados(fotografar(nav, url=SITE + c, l=390, a=760, escala=2, antes=NUMERO_DO_SITE), 'image/png') for c in ('', 'obras/0002/')]
        png = fotografar(nav, f'<body style="background:{COBRE}">' + ''.join(
            f'<img class="abs" src="{t}" style="width:270px;left:{x}px;top:{y}px;border-radius:18px;border:8px solid {TINTA}">'
            for t, x, y in zip(telas, (46, 344), (36, 90))), **medidas)
    else:
        return dados(capa_pronta, 'image/webp')
    return dados(png, 'image/png')


def cartao_obra(nav, n: str, titulo: str, imagem: bytes) -> bytes:
    return fotografar(nav, f'''<body style="border-top:14px solid {COBRE}">
      <img class="abs" src="{quadro(nav, n, imagem)}" style="right:0;top:0;width:660px;height:616px;object-fit:cover">
      <div class="abs" style="left:56px;top:64px;font-size:58px;color:{COBRE}">Op. {n}</div>
      <div class="abs" style="left:56px;top:158px;width:460px;font-size:62px;line-height:1.12;text-wrap:balance">{titulo}</div>
      <div class="abs" style="left:56px;bottom:52px;font-size:44px">Opifício</div>''', l=1200, a=630)


def cartao_geral(nav) -> bytes:
    return fotografar(nav, f'''<body style="border-top:14px solid {COBRE}">
      <div class="abs" style="left:84px;top:120px;font-size:262px;line-height:1">Opifício</div>
      <div class="abs" style="left:96px;top:424px;font-size:78px;line-height:1.1;color:{COBRE}">Engenho e arte.</div>''', l=1200, a=630)


def icone(nav, lado: int) -> bytes:
    svg = arquivo('public/favicon-op0007.svg')
    return fotografar(nav, f'<img class="abs" src="{svg}" style="inset:0;margin:auto;width:74%">', l=lado, a=lado)


def salvar(png: bytes, destino: str, **opcoes) -> bytes:
    saida = RAIZ / destino
    saida.parent.mkdir(parents=True, exist_ok=True)
    Image.open(io.BytesIO(png)).convert('RGB').save(saida, **opcoes)
    print(destino, saida.stat().st_size // 1024, 'KB')
    return saida.read_bytes()


with sync_playwright() as p:
    nav = p.chromium.launch(channel='chrome')
    pedidas = sys.argv[1:]
    for n, titulo in OBRAS.items():
        if pedidas and n not in pedidas:
            continue
        imagem = salvar(capa(nav, n), f'src/obras/{n}/capa.webp', quality=86, method=6)
        salvar(cartao_obra(nav, n, titulo, imagem), f'public/cartoes/{n}.jpg', quality=86)
    if not pedidas:
        salvar(cartao_geral(nav), 'public/cartoes/opificio.jpg', quality=88)
        for lado in (180, 192, 512):
            salvar(icone(nav, lado), f'public/icone-{lado}.png', optimize=True)
    nav.close()
