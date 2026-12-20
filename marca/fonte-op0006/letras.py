"""Desenho das letras da Op.0006.

Cada função recebe os parâmetros do peso (Regular ou Bold) e devolve a forma crua, com cantos vivos;
quem arredonda é geometria.suavizar(). As letras do logotipo (O, p, i, f, c, o e o ponto) vêm primeiro:
foram refeitas com curvas verdadeiras sobre o desenho original (origem/Op0005-*.ttf), e é dele que saem
as medidas de todas as outras. Os algarismos derivam do IBM Plex Mono (ver gerar.py).
"""
from types import SimpleNamespace as NS

from geometria import *

# s/h: haste e filete das minúsculas; S/H: das maiúsculas; sf/pj: altura e projeção da serifa;
# rc/rv: raio dos cantos internos e externos; cn: vão interno do n.
REG = NS(nome='Regular', s=100, h=62, S=112, H=70, sf=56, pj=62, rc=24, rv=13, b=0, ponto=124, cn=200, lat=0)
BOLD = NS(nome='Bold', s=146, h=92, S=164, H=102, sf=80, pj=56, rc=26, rv=19, b=1, ponto=181, cn=172, lat=-4)

XH, CAP, ASC, DESC = 500, 720, 730, -220
R_, S_, D_ = 28, 22, 10  # folgas laterais: lado redondo, serifa, diagonal
TAB = 'tab'              # largura fixa de 600, a dos algarismos
G = {}                   # nome -> (caractere, função, folga esquerda, folga direita, fator do raio interno)


def glifo(nome, uni, le, ld, rc=1.0):
    def dec(f):
        G[nome] = (uni, f, le, ld, rc)
        return f
    return dec


def cru(nome, p):
    return G[nome][1](p)


def com(p, **k):
    return NS(**{**vars(p), **k})


def U(*a):
    return unary_union(a)


# ---------- peças ----------
def haste(p, x, y0, y1):
    return ret(x, y0, x + p.s, y1)


def serifa(p, x0, x1, y, e=1, d=1):
    """Serifa com base em y sob uma haste de x0 a x1; e, d: quanto projeta para cada lado."""
    return ret(x0 - p.pj * e, y, x1 + p.pj * d, y + p.sf)


def topo(p, x0, x1, y, e=1, d=1):
    return serifa(p, x0, x1, y - p.sf, e, d)


def redondo(p, x0):
    return anel(x0, -10, x0 + 476 + 14 * p.b, 510, p.s, p.h - 6)


def arco(p, xi, xr, top=510, cy=325):
    """Arco de n, m, h: nasce da haste de borda interna xi e desce na borda externa xr."""
    xl = xi - 46
    fora = elipse((xl + xr) / 2, cy, (xr - xl) / 2, top - cy, 2.25)
    dentro = elipse((xi - 6 + xr - p.s) / 2, cy, (xr - p.s - xi + 6) / 2, top - cy - p.h - 4, 2.15)
    return (fora - dentro - ret(-900, -900, 2000, cy)) | ret(xr - p.s, cy - 1, xr, cy + 1)


def bojo(x0, y0, y1, xr, S, H, rx):
    """Bojo de B, D, P, R: reto junto à haste e elíptico à direita."""
    m, ry, cx = (y0 + y1) / 2, (y1 - y0) / 2, xr - rx
    fora = ret(x0, y0, cx, y1) | elipse(cx, m, rx, ry)
    dentro = ret(x0 - 1, y0 + H, cx, y1 - H) | elipse(cx, m, rx - S, ry - H)
    return (fora - dentro) & ret(x0, -900, 3000, 2000)


def cunha(x, y, k):
    """Corte oblíquo dos terminais de C, G e afins: abre para a direita a partir de (x, y)."""
    return pol((x, y), (x + 900, y + 900 * k), (x + 900, y - 900 * k))


# ---------- letras do logotipo ----------
def ponto(p, x=0, y=0):
    r = p.ponto / 2
    return elipse(x, y + r, r, r)


glifo('O', 'O', 20, 20)(lambda p: anel(20, -8, 580, 732, p.S, 71 + 35 * p.b))
glifo('o', 'o', R_, R_)(lambda p: anel(62, -10, 538, 510, p.s, 64 + 32 * p.b))
glifo('c', 'c', R_, 24)(lambda p: anel(62, -10, 538, 510, p.s, 64 + 32 * p.b) - (cunha(362, 250, .9) if p.b else cunha(408.8, 250, 1.04)))
glifo('period', '.', 50, 50)(ponto)


@glifo('p', 'p', 14, R_)
def _(p):
    b = p.b
    rx, ry = (92, 159) if b else (138, 191)
    bojo_ = (elipse(338, 245, 238, 255) | ret(80, 245, 338, XH)) - elipse(338, 245, rx, ry)
    return U(bojo_, haste(p, 80, DESC, XH), ret(18 + 7 * b, XH - p.sf, 200, XH), ret(18 + 23 * b, DESC, 242 + 22 * b, DESC + 56 + 20 * b))


@glifo('dotlessi', 'ı', S_, S_)
def _(p):
    q = com(p, pj=62)
    x = 250 - 23 * p.b
    return U(haste(q, x, 0, XH), topo(q, x, x + p.s, XH, 1, 0), serifa(q, x, x + p.s, 0))


@glifo('i', 'i', S_, S_)
def _(p):
    return U(cru('dotlessi', p), ponto(p, 300, 580 - 4 * p.b))


@glifo('f', 'f', 16, 0)
def _(p):
    b = p.b
    c = 250
    gancho = traco([(c, 430), (c, 542), ((c, 626), (314, 685.4), (400, 685.4)), ((439, 685.4), (474, 676.5), (520, 660.5))], [p.s, p.s, 64 + 32 * b, 69 + 33 * b])
    return U(gancho, haste(p, c - p.s / 2, 0, 470), ret(145, 0, 355, p.sf), ret(95 + b, XH - p.sf, 415, XH))


# ---------- minúsculas ----------
@glifo('a', 'a', 26, 12)
def _(p):
    s, h, b = p.s, p.h, p.b
    xr = 428 + 26 * b
    c, e, t, f = xr - s / 2, 34 + s / 2, 510 - h / 2, -10 + h / 2
    corpo = traco([(96 - 6 * b, 392), ((118, 452), (170, t), (238, t)), ((322, t), (c, 424), (c, 340)), (c, 60)], [h * 1.25, h, s, s])
    bojo_ = traco([(c, 304), ((300, 298), (e + 26, 290), (e, 150)), ((e, 74), (122 + 20 * b, f), (196 + 10 * b, f)), ((286, f), (c - 10, 58), (c - 8, 170))],
                  [h * .95, s * .98, h * 1.02, h * .8])
    return U(corpo, bojo_, haste(p, xr - s, 0, 200), serifa(p, xr - s, xr, 0, 0, 1))


@glifo('b', 'b', 14, R_)
def _(p):
    base = ret(80, 0, 338, 60) - elipse(338, 250, 238, 260)
    return U(haste(p, 80, 0, ASC), topo(p, 80, 80 + p.s, ASC, 1, 0), redondo(p, 100), base)


@glifo('d', 'd', R_, S_)
def _(p):
    xr = 500 + 10 * p.b
    return U(haste(p, xr - p.s, 0, ASC), topo(p, xr - p.s, xr, ASC, 1, 0), serifa(p, xr - p.s, xr, 0, 0, 1), redondo(p, 4))


@glifo('e', 'e', R_, 24)
def _(p):
    L = 476 + 14 * p.b
    y = 232 + 4 * p.b
    vao = pol((L / 2, y), (900, y), (900, 140 - 42 * p.b - .9 * (960 - L)), (L - p.s - 4, 140 - 42 * p.b + .9 * (p.s - 56)), (L / 2, y - 40))
    return U(redondo(p, 0) - vao, ret(p.s * .6, y, L - 40, y + p.h * .92) & elipse(L / 2, 250, L / 2, 260))


@glifo('g', 'g', R_, 14)
def _(p):
    s, h = p.s, p.h
    xr = 500 + 10 * p.b
    c, f = xr - s / 2, DESC + h / 2 - 8
    cauda = traco([(c, 200), (c, -60), ((c, -136), (376, f), (262, f)), ((186, f), (122, -176), (78, -134))], [s, s, h, h * 1.3])
    return U(redondo(p, 4), haste(p, xr - s, 0, XH), topo(p, xr - s, xr, XH, 0, 1), cauda)


@glifo('h', 'h', 14, S_)
def _(p):
    xi = 80 + p.s
    xr = xi + p.cn + p.s
    return U(haste(p, 80, 0, ASC), topo(p, 80, xi, ASC, 1, 0), serifa(p, 80, xi, 0, 1, .86), arco(p, xi, xr), haste(p, xr - p.s, 0, 330), serifa(p, xr - p.s, xr, 0, .86, 1))


@glifo('dotlessj', 'ȷ', -96, 34)
def _(p):
    s, h = p.s, p.h
    c, f = 250 + s / 2, DESC + h / 2 - 4
    cauda = traco([(c, 300), (c, -50), ((c, -150), (c - 60, f), (c - 150, f)), ((c - 180, f), (c - 206, -186), (c - 226, -172))], [s, s, h, h * 1.2])
    return U(haste(p, 250, 0, XH), topo(p, 250, 250 + s, XH, 1, 0), cauda)


@glifo('k', 'k', 14, 8)
def _(p):
    b, xi = p.b, 80 + p.s
    return U(haste(p, 80, 0, ASC), topo(p, 80, xi, ASC, 1, 0), serifa(p, 80, xi, 0, 1, .7),
             diag(xi - 66, 106, xi + 232, XH - 20, p.h * 1.45) & ret(xi - 60, 0, 900, XH), ret(xi + 100, XH - p.sf, xi + 318, XH),
             diag(xi + 264, 20, xi + 86, 300, p.s * 1.2), ret(xi + 150 - 4 * b, 0, xi + 352 + 10 * b, p.sf))


@glifo('l', 'l', 14, S_)
def _(p):
    return U(haste(p, 250, 0, ASC), topo(p, 250, 250 + p.s, ASC, 1, 0), serifa(p, 250, 250 + p.s, 0))


@glifo('m', 'm', S_, S_)
def _(p):
    s = p.s * .97
    q = com(p, s=s)
    xi, cn = 80 + s, p.cn * .93
    x2, x3 = xi + cn + s, xi + 2 * (cn + s)
    return U(haste(q, 80, 0, XH), topo(q, 80, xi, XH, 1, 0), serifa(q, 80, xi, 0, 1, .8), arco(q, xi, x2), arco(q, x2, x3), haste(q, x2 - s, 0, 330),
             haste(q, x3 - s, 0, 330), serifa(q, x2 - s, x2, 0, .8, .8), serifa(q, x3 - s, x3, 0, .8, 1))


@glifo('n', 'n', S_, S_)
def _(p):
    xi = 80 + p.s
    xr = xi + p.cn + p.s
    return U(haste(p, 80, 0, XH), topo(p, 80, xi, XH, 1, 0), serifa(p, 80, xi, 0, 1, .86), arco(p, xi, xr), haste(p, xr - p.s, 0, 330), serifa(p, xr - p.s, xr, 0, .86, 1))


@glifo('q', 'q', R_, 14)
def _(p):
    xr = 500 + 10 * p.b
    return U(redondo(p, 4), haste(p, xr - p.s, DESC, XH), topo(p, xr - p.s, xr, XH, 0, .5), serifa(p, xr - p.s, xr, DESC))


@glifo('r', 'r', S_, 2)
def _(p):
    h, xi = p.h, 80 + p.s
    t = 506 - h / 2
    braco = traco([(xi - 34, 300), ((xi, 420), (xi + 60, t), (xi + 132, t)), ((xi + 160, t), (xi + 178, t - 8), (xi + 194, t - 20))], [h * .7, h * 1.1, h * 1.4])
    return U(haste(p, 80, 0, XH), topo(p, 80, xi, XH, 1, 0), serifa(p, 80, xi, 0, 1, 1.1), braco)


@glifo('s', 's', 30, 26)
def _(p):
    s, h = p.s, p.h
    L = 400 + 20 * p.b
    a, t, f = s / 2, 510 - h / 2, -10 + h / 2
    return traco([(L - 34, 378), ((L - 64, 446), (L - 120, t), (L / 2 - 4, t)), ((112, t), (6 + a, 446), (6 + a, 376)), ((6 + a, 290), (110, 276), (L / 2, 252)),
                  ((L - 110, 228), (L - a, 206), (L - a, 130)), ((L - a, 58), (L - 110, f), (L / 2, f)), ((112, f), (52, 44), (28, 128))],
                 [h * 1.3, h, s * .9, s * 1.04, s * .92, h, h * 1.35])


@glifo('t', 't', 14, 20)
def _(p):
    s, h = p.s, p.h
    c, f = 90 + s / 2, -10 + h / 2
    cauda = traco([(c, 300), (c, 150), ((c, 50), (c + 40, f), (c + 104, f)), ((c + 150, f), (c + 184, 40), (c + 204, 84))], [s, s, h * 1.1, h * .95])
    return U(pol((90, 200), (90, 630), (90 + s, 660), (90 + s, 200)), ret(12, XH - p.sf, 214 + s, XH), cauda)


@glifo('u', 'u', S_, S_)
def _(p):
    x1 = 80 + p.s + p.cn
    n = U(arco(p, 80 + p.s, x1 + p.s), haste(p, x1, 60, 330), haste(p, 80, 0, 440))
    return U(girar(n, 180, (x1 + p.s + 80) / 2, 250), haste(p, 80, 300, XH), topo(p, 80, 80 + p.s, XH, 1, 0),
             haste(p, x1, 0, XH), topo(p, x1, x1 + p.s, XH, .9, 0), serifa(p, x1, x1 + p.s, 0, 0, 1))


def ate(x0, y0, x1, y1, w):
    """Tudo o que fica à esquerda da borda direita de uma diagonal (apara a sobra da outra perna)."""
    k = (x1 - x0) / (y1 - y0)
    return pol((-900, -900), (x0 + w / 2 + k * (-900 - y0), -900), (x0 + w / 2 + k * (2000 - y0), 2000), (-900, 2000))


def ve(x, larg, alt, g, f):
    """V: diagonal grossa à esquerda, fina à direita."""
    m = x + larg / 2 + (g - f) * .22
    v = U(diag(m - 2, 0, x, alt, g), diag(m + 2, 0, x + larg, alt, f), ret(m - f * .62, 0, m + f * .62, 45))
    return v & ate(m + 2, 0, x + larg, alt, f), m


def topos_ve(p, x, larg, alt, g, f, e=.9, i=.75, j=1):
    return U(topo(p, x - g / 2 + 6, x + g / 2 - 6, alt, e, i), topo(p, x + larg - f / 2 + 4, x + larg + f / 2 - 4, alt, j, .95))


@glifo('v', 'v', D_, D_)
def _(p):
    L, g, f = 330 + 26 * p.b, p.s * 1.1, p.h * 1.2
    return U(ve(100, L, XH, g, f)[0], topos_ve(p, 100, L, XH, g, f))


@glifo('w', 'w', D_, D_)
def _(p):
    L, g, f = 292 + 34 * p.b, p.s * 1.06, p.h * 1.2
    return U(ve(100, L, XH, g, f)[0], ve(100 + L, L, XH, g, f)[0], topos_ve(p, 100, 2 * L, XH, g, f, .9, .6, .9), ret(100 + L - g / 2, XH - p.sf, 100 + L + g / 2, XH))


@glifo('x', 'x', D_, D_)
def _(p):
    L = 290 + 30 * p.b
    return U(diag(106 + L, 20, 100, XH - 20, p.s * 1.14), diag(100, 20, 96 + L, XH - 20, p.h * 1.35), ret(22, 0, 218, p.sf), ret(L - 2, 0, 194 + L, p.sf),
             ret(14, XH - p.sf, 206, XH), ret(L - 16, XH - p.sf, 180 + L, XH))


@glifo('y', 'y', D_, D_)
def _(p):
    L, g, f = 330 + 26 * p.b, p.s * 1.1, p.h * 1.22
    m = 100 + L / 2 + (g - f) * .22
    k = (98 + L - m) / XH
    xb = m + 2 + k * (DESC + 20)
    esq = diag(m - 2 + (m - 102) / XH * 80, -80, 100, XH, g) & ate(m + 2, 0, 100 + L, XH, f)
    esq -= ate(m + 2, 0, 100 + L, XH, -f) & ret(-900, -900, 2000, 0)
    return U(esq, diag(xb, DESC + 20, 100 + L, XH, f), topos_ve(p, 100, L, XH, g, f), ret(xb - 92, DESC, xb + 96, DESC + p.sf))


@glifo('z', 'z', 24, 26)
def _(p):
    L, h, g = 400 + 16 * p.b, p.h, p.s * 1.28
    return U(ret(16, XH - h, L - 6, XH), ret(0, 0, L, h), pol((4, 0), (g, 0), (L - 8, XH), (L - 4 - g, XH)), ret(16, XH - 148, 16 + h * .95, XH), ret(L - h * .95, 0, L, 156))


# ---------- maiúsculas ----------
def perna(p, x, e=(1, 1), d=(1, 1), w=None):
    """Haste de maiúscula com serifas; e, d = projeção (embaixo, em cima)."""
    w = w or p.S
    return U(ret(x, 0, x + w, CAP), serifa(p, x, x + w, 0, e[0], d[0]), topo(p, x, x + w, CAP, e[1], d[1]))


@glifo('A', 'A', D_, D_)
def _(p):
    xe, xd, m = 100, 556 + 30 * p.b, 322 + 14 * p.b
    f, g = p.H * 1.1, p.S * 1.1
    return U(diag(xe, 0, m - 8, CAP, f), diag(xd, 0, m + 6, CAP, g), ret(xe + 40, 190, xd - 40, 190 + p.H * .88),
             serifa(p, xe - f / 2 + 4, xe + f / 2 - 4, 0), serifa(p, xd - g / 2 + 6, xd + g / 2 - 6, 0, .95, .85))


@glifo('B', 'B', S_, R_)
def _(p):
    b = p.b
    return U(perna(p, 84, d=(0, 0)), bojo(104, 372 - p.H / 2, CAP, 500 + 30 * b, p.S * .94, p.H, 170), bojo(104, 0, 372 + p.H / 2, 546 + 26 * b, p.S, p.H, 196))


@glifo('C', 'C', 30, 24)
def _(p):
    b = p.b
    return (anel(20, -10, 580 + 20 * b, 730, p.S, p.H) - cunha(400 - 10 * b, 360, .92)) & ret(0, -100, 552 + 22 * b, 900)


@glifo('D', 'D', S_, 30)
def _(p):
    return U(perna(p, 84, d=(0, 0)), bojo(104, 0, CAP, 612 + 26 * p.b, p.S, p.H, 290))


def bracos_E(p, x, L, m):
    """Braços do E: L é a ponta de baixo e m a do meio."""
    H, b = p.H, p.b
    return U(ret(x, CAP - H, L - 14, CAP), ret(x, 0, L, H), ret(x, 372 - H / 2, m, 372 + H / 2), ret(L - 14 - H, CAP - 172, L - 14, CAP),
             ret(L - H, 0, L, 184), ret(m - H * .9, 290 - 14 * b, m, 454 + 14 * b))


@glifo('E', 'E', S_, 24)
def _(p):
    return U(perna(p, 84, d=(0, 0)), bracos_E(p, 84, 522 + 20 * p.b, 420 + 10 * p.b))


@glifo('F', 'F', S_, 16)
def _(p):
    b, H = p.b, p.H
    L, m = 506 + 20 * b, 414 + 10 * b
    return U(perna(p, 84, d=(1.1, 0)), ret(84, CAP - H, L, CAP), ret(84, 352 - H / 2, m, 352 + H / 2), ret(L - H, CAP - 180, L, CAP), ret(m - H * .9, 270 - 14 * b, m, 434 + 14 * b))


@glifo('G', 'G', 30, 18)
def _(p):
    b = p.b
    xh = 560 + 22 * b
    c = anel(20, -10, 580 + 20 * b, 730, p.S, p.H)
    c = c - (cunha(400 - 10 * b, 360, .92) & ret(0, 360, 2000, 2000)) - ret(380, 330, 2000, 361)
    c = c & (ret(0, -100, 552 + 22 * b, 900) | ret(0, -100, xh, 330))
    return U(c, ret(xh - p.S, 200, xh, 330) & elipse(300 + 10 * b, 360, 280 + 10 * b, 370), ret(xh - p.S - 104, 330 - p.sf, xh + 52, 330))


@glifo('H', 'H', S_, S_)
def _(p):
    d = 396 + 34 * p.b
    return U(perna(p, 84, d=(.9, .9)), perna(p, 84 + d, e=(.9, .9)), ret(90, 364 - p.H / 2, 90 + d, 364 + p.H / 2))


@glifo('I', 'I', S_, S_)
def _(p):
    return perna(p, 84)


@glifo('J', 'J', 20, S_)
def _(p):
    S, H = p.S, p.H
    c, f = 300 + S / 2, -10 + H / 2
    g = traco([(c, 400), (c, 190), ((c, 60), (c - 60, f), (c - 150, f)), ((c - 230, f), (c - 270, 60), (c - 276, 170))], [S, S, H, H * 1.35])
    return U(g, ret(300, 300, 300 + S, CAP), topo(p, 300, 300 + S, CAP, 1.2, 1))


@glifo('K', 'K', S_, 6)
def _(p):
    xi, b = 84 + p.S, p.b
    return U(perna(p, 84, d=(.8, .8)), diag(xi - 68, 182, xi + 300, CAP - 30, p.H * 1.35) & ret(xi - 60, 0, 900, CAP), diag(xi + 356 + 10 * b, 20, xi + 120, 440, p.S * 1.14),
             ret(xi + 178, CAP - p.sf, xi + 408, CAP), ret(xi + 246, 0, xi + 460 + 16 * b, p.sf))


@glifo('L', 'L', S_, 18)
def _(p):
    L = 500 + 20 * p.b
    return U(perna(p, 84, d=(0, 1.1)), ret(84, 0, L, p.H), ret(L - p.H, 0, L, 196))


@glifo('M', 'M', S_, S_)
def _(p):
    f, S = p.H * 1.12, p.S
    x0, x1 = 100, 660 + 50 * p.b
    m = (x0 + x1) / 2 + 10
    meio = U(diag(m, 130, x0 + 50, CAP, S * 1.16), diag(m + 6, 130, x1 + 20, CAP, f), ret(m - 40, 130, m + 30, 180)) & ate(m + 6, 130, x1 + 20, CAP, f)
    return U(ret(x0, 0, x0 + f, CAP), serifa(p, x0, x0 + f, 0), ret(x1 - S + f, 0, x1 + f, CAP), serifa(p, x1 - S + f, x1 + f, 0, .9, 1), meio,
             ret(x0 - p.pj, CAP - p.sf, x0 + f, CAP), topo(p, x1 - S + f, x1 + f, CAP, 0, 1))


@glifo('N', 'N', S_, S_)
def _(p):
    f, g = p.H * 1.12, p.S * 1.16
    x0, x1 = 100, 540 + 40 * p.b
    return U(ret(x0, 0, x0 + f, CAP), serifa(p, x0, x0 + f, 0), ret(x1, 0, x1 + f, CAP), topo(p, x1, x1 + f, CAP),
             pol((x0, CAP), (x0 + g, CAP), (x1 + f, 0), (x1 + f - g, 0)), ret(x0 - p.pj, CAP - p.sf, x0 + f, CAP))


@glifo('P', 'P', S_, 24)
def _(p):
    return U(perna(p, 84, d=(1.1, 0)), bojo(104, 300, CAP, 534 + 30 * p.b, p.S, p.H, 208))


@glifo('Q', 'Q', 20, 14)
def _(p):
    S, H = p.S, p.H
    rabo = traco([(350, 18), ((400, -10), (420, -60), (484, -108)), ((520, -134), (566, -136), (612, -112))], [S * .7, S * .86, H * .95])
    return U(anel(20, -8, 580, 732, S, H + 1), rabo)


@glifo('R', 'R', S_, 8)
def _(p):
    b = p.b
    return U(perna(p, 84, d=(1, 0)), bojo(104, 336, CAP, 530 + 30 * b, p.S, p.H, 198), diag(510 + 22 * b, 20, 330, 372, p.S * 1.12), ret(408 + 10 * b, 0, 606 + 34 * b, p.sf))


@glifo('S', 'S', 34, 30)
def _(p):
    S, H = p.S, p.H
    L = 480 + 30 * p.b
    a, t, f = S / 2, 730 - H / 2, -10 + H / 2
    return traco([(L - 40, 548), ((L - 70, 650), (L - 140, t), (L / 2 - 4, t)), ((126, t), (8 + a, 636), (8 + a, 544)), ((8 + a, 420), (130, 402), (L / 2, 366)),
                  ((L - 130, 330), (L - a, 306), (L - a, 184)), ((L - a, 84), (L - 128, f), (L / 2, f)), ((130, f), (56, 70), (30, 190))],
                 [H * 1.3, H, S * .9, S * 1.04, S * .92, H, H * 1.35])


@glifo('T', 'T', 16, 16)
def _(p):
    L, H = 560 + 24 * p.b, p.H
    a, b = (L - p.S) / 2, (L + p.S) / 2
    return U(ret(0, CAP - H, L, CAP), ret(0, CAP - 190, H, CAP), ret(L - H, CAP - 190, L, CAP), ret(a, 0, b, CAP), serifa(p, a, b, 0, 1.2, 1.2))


@glifo('U', 'U', S_, S_)
def _(p):
    f = p.H * 1.12
    x0, x1 = 84, 536 + 30 * p.b
    xa = x0 + p.S
    fora = ret(x0, 250, x1 + f, CAP) | elipse((x0 + x1 + f) / 2, 250, (x1 + f - x0) / 2, 260, 2.15)
    dentro = ret(xa, 250, x1, 900) | elipse((xa + x1) / 2, 250, (x1 - xa) / 2, 260 - p.H, 2.15)
    return U(fora - dentro, topo(p, x0, xa, CAP, 1, .9), topo(p, x1, x1 + f, CAP))


@glifo('V', 'V', D_, D_)
def _(p):
    L, g, f = 446 + 30 * p.b, p.S * 1.1, p.H * 1.12
    return U(ve(110, L, CAP, g, f)[0], topos_ve(p, 110, L, CAP, g, f, .9, .8))


@glifo('W', 'W', D_, D_)
def _(p):
    L, g, f = 380 + 40 * p.b, p.S * 1.06, p.H * 1.12
    return U(ve(110, L, CAP, g, f)[0], ve(110 + L, L, CAP, g, f)[0], topos_ve(p, 110, 2 * L, CAP, g, f, .9, .7), ret(110 + L - g / 2, CAP - p.sf, 110 + L + g / 2, CAP))


@glifo('X', 'X', D_, D_)
def _(p):
    L = 396 + 34 * p.b
    return U(diag(120 + L, 20, 110, CAP - 20, p.S * 1.14), diag(106, 20, 104 + L, CAP - 20, p.H * 1.25), ret(18, 0, 232, p.sf), ret(L - 6, 0, 226 + L, p.sf),
             ret(8, CAP - p.sf, 230, CAP), ret(L - 12, CAP - p.sf, 200 + L, CAP))


@glifo('Y', 'Y', D_, D_)
def _(p):
    g, f, L = p.S * 1.12, p.H * 1.2, 424 + 30 * p.b
    c = 116 + L / 2
    return U(ret(c - p.S / 2, 0, c + p.S / 2, 330), serifa(p, c - p.S / 2, c + p.S / 2, 0, 1.1, 1.1), diag(c + 4, 284, 110, CAP - 10, g),
             diag(c + p.S * .18, 284, 110 + L, CAP - 10, f), topos_ve(p, 110, L, CAP, g, f, .9, .7, .95))


@glifo('Z', 'Z', 26, 28)
def _(p):
    L, H, g = 500 + 24 * p.b, p.H, p.S * 1.26
    return U(ret(16, CAP - H, L - 8, CAP), ret(0, 0, L, H), pol((4, 0), (g, 0), (L - 10, CAP), (L - 6 - g, CAP)), ret(16, CAP - 186, 16 + H, CAP), ret(L - H, 0, L, 196))


# ---------- letras de outras línguas ----------
@glifo('ae', 'æ', 26, 24)
def _(p):
    xr = 428 + 26 * p.b
    return U(cru('a', p) - ret(xr - p.s * .2, -100, 900, 60), mover(cru('e', p), xr - p.s - 2))


@glifo('oe', 'œ', R_, 24)
def _(p):
    return U(redondo(p, 0), mover(cru('e', p), 476 + 14 * p.b - p.s))


@glifo('AE', 'Æ', D_, 24)
def _(p):
    b, H = p.b, p.H
    xs, L, f = 400 + 30 * b, 800 + 60 * b, H * 1.1
    return U(diag(100, 0, xs + 20, CAP, f), serifa(p, 104 - f / 2, 96 + f / 2, 0), ret(170, 190, xs + 40, 190 + H * .88), ret(xs, 0, xs + p.S, CAP),
             serifa(p, xs, xs + p.S, 0, .8, 0), bracos_E(p, xs - 6, L, L - 102))


@glifo('OE', 'Œ', 30, 24)
def _(p):
    b = p.b
    xs, L = 350 + 24 * b, 850 + 60 * b
    o = anel(20, -8, 2 * xs + p.S - 40, 728, p.S, p.H) & ret(0, -100, xs + p.S / 2, 900)
    return U(o, ret(xs, 0, xs + p.S, CAP), bracos_E(p, xs, L, L - 102))


@glifo('germandbls', 'ß', 14, 28)
def _(p):
    s, h, b = p.s, p.h, p.b
    c, t, f = 80 + s / 2, 740 - h / 2, -10 + h / 2
    d = 500 + 40 * b - s / 2
    g = traco([(c, 300), (c, 530), ((c, 660), (190 + 20 * b, t), (290 + 10 * b, t)), ((390, t), (430 + 20 * b, 690), (430 + 20 * b, 600)),
               ((430 + 20 * b, 520), (300 + 20 * b, 500), (300 + 20 * b, 420)), ((300 + 20 * b, 330), (d, 310), (d, 160)), ((d, 50), (420, f), (350 + 10 * b, f)),
               ((310, f), (280 + 14 * b, f + 24), (256 + 16 * b, f + 54))], [s, s, h, s * .85, s * .8, s * .95, h, h * 1.1])
    return U(g, haste(p, 80, 0, 400), serifa(p, 80, 80 + s, 0, 1, .3))


@glifo('thorn', 'þ', 14, R_)
def _(p):
    return U(haste(p, 80, DESC, ASC), topo(p, 80, 80 + p.s, ASC, 1, 0), serifa(p, 80, 80 + p.s, DESC), redondo(p, 100))


@glifo('Thorn', 'Þ', S_, 24)
def _(p):
    return U(perna(p, 84), bojo(104, 160, 570, 534 + 30 * p.b, p.S, p.H, 200))


@glifo('eth', 'ð', R_, R_)
def _(p):
    s, h = p.s, p.h
    L = 476 + 14 * p.b
    return U(anel(0, -10, L, 470, s, h - 6), traco([(150, 700), ((300, 660), (L - s / 2, 500), (L - s / 2, 230))], [h * 1.2, s]), traco([(170, 540), (410, 680)], [h * .85, h * .85]))


@glifo('Eth', 'Ð', 14, 30)
def _(p):
    return U(cru('D', p), ret(0, 364 - p.H / 2, 330, 364 + p.H / 2))


@glifo('lslash', 'ł', 10, 12)
def _(p):
    k = 440 + 20 * p.b
    return U(cru('l', p), pol((160, 280), (k, 420), (k, 420 + p.h), (160, 280 + p.h)))


@glifo('Lslash', 'Ł', 14, 18)
def _(p):
    k = 340 + 30 * p.b
    return U(cru('L', p), pol((10, 270), (k, 440), (k, 440 + p.H), (10, 270 + p.H)))


@glifo('oslash', 'ø', R_, R_)
def _(p):
    return U(redondo(p, 0), diag(40, -50, 436 + 14 * p.b, 550, p.h * 1.1))


@glifo('Oslash', 'Ø', 26, 26)
def _(p):
    return U(anel(20, -8, 580, 732, p.S, p.H + 1), diag(80, -50, 520, 774, p.H * 1.05))


# ---------- acentos (na altura das minúsculas, centrados em x = 0); o agudo e o grave vêm do í ----------
def _circunflexo(p):
    e = p.h * .95
    return pol((-130, 580), (-40, 722), (40, 722), (130, 580), (130 - e * 1.25, 580), (0, 722 - e * .95), (-130 + e * 1.25, 580))


def _til(p):
    e = p.h * .92
    return traco([(-140, 594), ((-120, 660), (-84, 690), (-46, 674)), ((-10, 660), (10, 640), (46, 628)), ((84, 614), (120, 640), (140, 706))], [e * .8, e * 1.05, e * 1.05, e * .8])


def _trema(p):
    r = p.ponto * .46
    return U(*[elipse(x * (r + 34), 636 + 8 * p.b, r, r) for x in (-1, 1)])


def _anel(p):
    r, y = 92 + 12 * p.b, 660 + 8 * p.b
    return anel(-r, y - r, r, y + r, p.h * .74, p.h * .74)


def _cedilha(p):
    e = p.h * .86
    return U(ret(-22, -60, 22 + 10 * p.b, 24), traco([(-8, -44), ((50, -38), (92, -70), (88, -124)), ((84, -186), (10, -206), (-86, -186))], [e * .7, e * 1.25, e]))


ACENTOS = {
    'circumflexcomb': _circunflexo, 'caroncomb': lambda p: affinity.scale(_circunflexo(p), 1, -1, origin=(0, 651)), 'tildecomb': _til,
    'dieresiscomb': _trema, 'ringcomb': _anel, 'cedillacomb': _cedilha,
}


# ---------- pontuação ----------
def virgula(p, x=0, y=0):
    k = p.ponto / 124
    cauda = [(62, 62), (60, 20), (44, -40), (8, -96), (-34, -128), (-52, -104), (-22, -66), (-6, -28), (-4, 20)]
    return U(ponto(p, x, y), pol(*[(x + a * k, y + c * k) for a, c in cauda]))


def apostrofo(p, x=0):
    return virgula(p, x, ASC - p.ponto)


def aspa_aberta(p, x=0):
    return girar(apostrofo(p, x), 180, x, ASC - 126 * p.ponto / 124)


def passo(p):
    return p.ponto + 56


def aspa_reta(p, x=0):
    w = p.ponto * .86
    return pol((x - w * .32, 470), (x + w * .32, 470), (x + w * .5, ASC), (x - w * .5, ASC))


def exclamacao(p):
    w = p.ponto
    return U(ponto(p), pol((-w * .3, 210 + 40 * p.b), (w * .3, 210 + 40 * p.b), (w * .5, CAP), (-w * .5, CAP)))


def interrogacao(p):
    S, H, b = p.S, p.H, p.b
    c, t, m = 420 + 30 * b - S / 2, 732 - H / 2, 210 + 8 * b
    return U(traco([(30, 548), ((56, 660), (120, t), (210, t)), ((320, t), (c, 660), (c, 560)), ((c, 420), (m, 420), (m, 216 + 34 * b))], [H * 1.35, H, S, H * 1.25]), ponto(p, m))


def angular(p, x=0):
    e = p.h * 1.25
    return pol((x, 250), (x + 130, 440), (x + 130 + e, 440), (x + e, 250), (x + 130 + e, 60), (x + 130, 60))


def travessao(larg):
    return lambda p: ret(0, 262 - p.h * .55, larg, 262 + p.h * .55)


def parentese(p):
    c = p.s / 2
    return traco([(230, 800), ((120, 690), (c, 520), (c, 300)), ((c, 80), (120, -90), (230, -200))], [p.h * .8, p.s, p.h * .8])


def colchete(p):
    return U(ret(0, -190, p.s * .85, 790), ret(0, 790 - p.h, 190, 790), ret(0, -190, 190, -190 + p.h))


def chave(p):
    w, h = p.s * .85, p.h
    cima = traco([(260, 790 - h / 2), ((170, 790 - h / 2), (130, 750), (130, 650)), (130, 430), ((130, 340), (100, 300), (30, 300))], [h, w, w, h * .9])
    return U(cima, affinity.scale(cima, 1, -1, origin=(0, 300)))


for nome, uni, e, d, rc, f in [
    ('comma', ',', 46, 46, .4, virgula),
    ('colon', ':', 50, 50, 1, lambda p: U(ponto(p), ponto(p, 0, 490 - p.ponto))),
    ('semicolon', ';', 46, 50, .4, lambda p: U(virgula(p), ponto(p, 0, 490 - p.ponto))),
    ('periodcentered', '·', 60, 60, 1, lambda p: ponto(p, 0, 300 - p.ponto / 2)),
    ('bullet', '•', 60, 60, 1, lambda p: elipse(0, 330, 118 + 14 * p.b, 118 + 14 * p.b)),
    ('ellipsis', '…', 50, 50, 1, lambda p: U(*[ponto(p, i * (250 + 40 * p.b)) for i in range(3)])),
    ('exclam', '!', 60, 60, 1, exclamacao),
    ('exclamdown', '¡', 60, 60, 1, lambda p: girar(exclamacao(p), 180, 0, 250)),
    ('question', '?', 34, 34, 1, interrogacao),
    ('questiondown', '¿', 34, 34, 1, lambda p: girar(interrogacao(p), 180, 220, 250)),
    ('quoteright', '’', 40, 40, .4, apostrofo),
    ('quoteleft', '‘', 40, 40, .4, aspa_aberta),
    ('quotedblright', '”', 40, 40, .4, lambda p: U(apostrofo(p), apostrofo(p, passo(p)))),
    ('quotedblleft', '“', 40, 40, .4, lambda p: U(aspa_aberta(p), aspa_aberta(p, passo(p)))),
    ('quotesinglbase', '‚', 46, 46, .4, virgula),
    ('quotedblbase', '„', 46, 46, .4, lambda p: U(virgula(p), virgula(p, passo(p)))),
    ('quotesingle', "'", 46, 46, 1, aspa_reta),
    ('quotedbl', '"', 46, 46, 1, lambda p: U(aspa_reta(p), aspa_reta(p, passo(p) - 10))),
    ('guilsinglleft', '‹', 34, 40, 1, angular),
    ('guillemotleft', '«', 34, 40, 1, lambda p: U(angular(p), angular(p, 178 + 34 * p.b))),
    ('guilsinglright', '›', 40, 34, 1, lambda p: espelhar(angular(p))),
    ('guillemotright', '»', 40, 34, 1, lambda p: espelhar(U(angular(p), angular(p, 178 + 34 * p.b)))),
    ('hyphen', '-', 44, 44, 1, travessao(220)),
    ('softhyphen', '\u00ad', 44, 44, 1, travessao(220)),
    ('endash', '–', 30, 30, 1, travessao(440)),
    ('emdash', '—', 30, 30, 1, travessao(820)),
    ('underscore', '_', 0, 0, 1, lambda p: ret(0, -150, 500, -150 + p.h)),
    ('macron', '¯', 30, 30, 1, lambda p: ret(0, 610, 260, 610 + p.h)),
    ('parenleft', '(', 46, 20, 1, parentese),
    ('parenright', ')', 20, 46, 1, lambda p: espelhar(parentese(p))),
    ('bracketleft', '[', 60, 20, 1, colchete),
    ('bracketright', ']', 20, 60, 1, lambda p: espelhar(colchete(p))),
    ('braceleft', '{', 20, 20, .6, chave),
    ('braceright', '}', 20, 20, .6, lambda p: espelhar(chave(p))),
    ('slash', '/', 10, 10, 1, lambda p: diag(0, -120, 320, 790, p.h * 1.25)),
    ('backslash', '\\', 10, 10, 1, lambda p: diag(320, -120, 0, 790, p.h * 1.25)),
    ('bar', '|', 80, 80, 1, lambda p: ret(0, -220, p.h * 1.1, 820)),
    ('brokenbar', '¦', 80, 80, 1, lambda p: U(ret(0, -220, p.h * 1.1, 240), ret(0, 360, p.h * 1.1, 820))),
]:
    G[nome] = (uni, f, e, d, rc)


# ---------- matemática ----------
def esp(p):
    return p.h * 1.08


def barra(p, y, x0=70, x1=530):
    return ret(x0, y - esp(p) / 2, x1, y + esp(p) / 2)


def pilar(p, y0, y1):
    return ret(300 - esp(p) / 2, y0, 300 + esp(p) / 2, y1)


def iguais(p):
    k = 92 + 10 * p.b
    return U(barra(p, 350 + k), barra(p, 350 - k))


def menor(p):
    e = esp(p) * 1.1
    return pol((80, 350 + e / 2), (80, 350 - e / 2), (520, 130), (520, 130 + e), (190 + 10 * p.b, 350), (520, 570 - e), (520, 570))


for nome, uni, rc, f in [
    ('plus', '+', 1, lambda p: U(barra(p, 350), pilar(p, 120, 580))),
    ('minus', '−', 1, lambda p: barra(p, 350)),
    ('equal', '=', 1, iguais),
    ('notequal', '≠', .3, lambda p: U(iguais(p), diag(190, 100, 410, 600, esp(p)))),
    ('plusminus', '±', 1, lambda p: U(barra(p, 410), pilar(p, 210, 610), barra(p, 70))),
    ('divide', '÷', 1, lambda p: U(barra(p, 350), ponto(p, 300, 560 - p.ponto / 2), ponto(p, 300, 140 - p.ponto / 2))),
    ('multiply', '×', 1, lambda p: girar(U(barra(p, 350, 80, 520), pilar(p, 130, 570)), 45, 300, 350)),
    ('less', '<', 1, menor),
    ('greater', '>', 1, lambda p: espelhar(menor(p), 300)),
    ('lessequal', '≤', 1, lambda p: U(mover(menor(p), 0, 70), barra(p, 70))),
    ('greaterequal', '≥', 1, lambda p: U(mover(espelhar(menor(p), 300), 0, 70), barra(p, 70))),
    ('logicalnot', '¬', 1, lambda p: U(barra(p, 400), ret(530 - esp(p), 190, 530, 400))),
    ('asciitilde', '~', 1, lambda p: traco([(80, 300), ((120, 400), (190, 420), (270, 372)), ((350, 324), (430, 300), (520, 406))], [p.h * .9, p.h * 1.15, p.h * .9])),
    ('asciicircum', '^', 1, lambda p: pol((110, 430), (250, 720), (350, 720), (490, 430), (490 - p.h * 1.3, 430), (300, 720 - p.h * 1.2), (110 + p.h * 1.3, 430))),
]:
    G[nome] = (uni, f, TAB, TAB, rc)


# ---------- sinais ----------
def anel_pct(p):
    return anel(0, -10, 310 + 20 * p.b, 380, p.s * .78, p.h * .8)


@glifo('percent', '%', 34, 34, .5)
def _(p):
    b = p.b
    return U(mover(anel_pct(p), 0, 350), mover(anel_pct(p), 450 + 40 * b), diag(180, -10, 590 + 50 * b, 730, p.h * .9))


@glifo('perthousand', '‰', 34, 34, .5)
def _(p):
    return U(cru('percent', p), mover(anel_pct(p), 800 + 90 * p.b))


@glifo('numbersign', '#', TAB, TAB, .5)
def _(p):
    e = p.h * 1.02
    return U(diag(160, 0, 230, CAP, e), diag(370, 0, 440, CAP, e), ret(30, 226 - e / 2, 545, 226 + e / 2), ret(55, 494 - e / 2, 570, 494 + e / 2))


@glifo('dollar', '$', TAB, TAB, .7)
def _(p):
    g = mover(escalar(cru('S', p), .98 - .02 * p.b, .86, (0, 360)), 60 - 8 * p.b)
    e = p.h * .5
    return U(g, ret(300 - e, 650, 300 + e, 800), ret(300 - e, -80, 300 + e, 66))


@glifo('Euro', '€', TAB, TAB, .7)
def _(p):
    e = p.h * .4
    c = anel(96, -10, 620 + 30 * p.b, 718, p.S * .9, p.H) - cunha(420, 354, .92)
    return U(c & ret(0, -100, 566, 900), ret(20, 412 - e, 440, 412 + e), ret(20, 290 - e, 410, 290 + e))


@glifo('sterling', '£', TAB, TAB, .7)
def _(p):
    S, H = p.S, p.H
    t = 718 - H / 2
    g = traco([(510, 560), ((480, 660), (430, t), (350, t)), ((250, t), (200, 650), (200, 550)), ((200, 430), (250, 380), (250, 250)), ((250, 160), (200, 90), (120, 50))],
              [H * 1.25, H, S * .9, S * .95, H])
    return U(g, ret(60, 0, 520, H), ret(540 - H, 0, 540, 170), ret(70, 330, 430, 330 + p.h * .95))


@glifo('yen', '¥', TAB, TAB, .6)
def _(p):
    g = escalar(cru('Y', p), .86 - .05 * p.b, 1)
    x0, _, x1, _ = g.bounds
    e = p.h * .42
    return U(mover(g, 300 - (x0 + x1) / 2), ret(110, 260 - e, 490, 260 + e), ret(110, 140 - e, 490, 140 + e))


@glifo('cent', '¢', TAB, TAB, .7)
def _(p):
    e = p.h * .5
    c = anel(62, 50, 538, 570, p.s, p.h) - cunha(390, 310, .9)
    return U(c & ret(0, -100, 520, 900), ret(310 - e, 520, 310 + e, 660), ret(310 - e, -40, 310 + e, 90))


@glifo('currency', '¤', TAB, TAB, .7)
def _(p):
    e = p.h
    return U(anel(130, 180, 470, 520, e * 1.2, e * 1.2), *[girar(ret(440, 350 - e / 2, 570, 350 + e / 2), a, 300, 350) for a in (45, 135, 225, 315)])


@glifo('ampersand', '&', 30, 12)
def _(p):
    S, H, b = p.S, p.H, p.b
    a, t, f = 20 + S / 2, 730 - H / 2, -10 + H / 2
    g = traco([(650 + 30 * b, -60), ((500, 110), (190, 420), (162 + 10 * b, 560)), ((150, 650), (214, t), (290 + 6 * b, t)), ((370, t), (430 + 10 * b, 680), (424 + 10 * b, 590)),
               ((418, 500), (330, 440), (220, 390)), ((110, 340), (a, 270), (a, 180)), ((a, 80), (160, f), (250, f)), ((400, f), (530 + 10 * b, 110), (560 + 10 * b, 330))],
              [S * .95, S * .9, H * .95, S * .8, H * 1.15, S, H, H * .95])
    g -= ret(440, -300, 2000, 0)
    return U(g, ret(440 + 30 * b, 340, 670 + 20 * b, 340 + p.sf))


@glifo('at', '@', 34, 34, .5)
def _(p):
    e, h = p.s * .72, p.h * .86
    fora = anel(0, -170, 860, 700, e, h) - pol((430, 265), (1000, 265), (1000, -300), (720, -300), (600, -20))
    c, y, d = 566 + 6 * p.b, 82 + h / 2, 860 - e / 2
    perna_ = traco([(c + 6, 462), (c - 14, 190), ((c - 14, 110), (c + 30, y), (c + 76, y)), ((c + 180, y), (d, 160), (d, 275))], [e, e, h, e])
    return U(fora, anel(220, 80, c, 470, e, h), perna_)


@glifo('asterisk', '*', 40, 40, .5)
def _(p):
    q = pol((-p.h * .32, 0), (p.h * .32, 0), (p.h * .62, 180), (-p.h * .62, 180))
    return mover(U(*[girar(q, 72 * i, 0, 0) for i in range(5)]), 0, 550)


@glifo('section', '§', 40, 40, .6)
def _(p):
    h, s = p.h, p.s * .86
    L = 380 + 24 * p.b
    a, t = s / 2, 732 - h / 2
    cima = traco([(L - 34, 610), ((L - 60, 690), (260, t), (L / 2, t)), ((90, t), (20 + a, 680), (20 + a, 610)), ((20 + a, 500), (L - a, 480), (L - a, 330)), ((L - a, 260), (L - 70, 220), (L - 120, 196))],
                 [h * 1.2, h, s, s, h])
    return U(cima, girar(cima, 180, L / 2, 290))


@glifo('paragraph', '¶', 40, 50)
def _(p):
    e = p.h * 1.2
    return U(ret(240, -120, 240 + e, CAP), ret(400, -120, 400 + e, CAP), ret(220, CAP - p.h, 450 + e, CAP), elipse(230, 530, 210, 190) & ret(0, 0, 250, 900))


def cruz(p, *ys):
    e = p.h * .62
    return U(ret(180 - e, -100, 180 + e, CAP), *[ret(0, y - e, 360, y + e) for y in ys])


glifo('dagger', '†', 40, 40)(lambda p: cruz(p, 470))
glifo('daggerdbl', '‡', 40, 40)(lambda p: cruz(p, 520, 110))
glifo('degree', '°', 40, 40)(lambda p: anel(0, 470 - 20 * p.b, 260 + 20 * p.b, 730, p.h, p.h))
glifo('mu', 'µ', S_, S_)(lambda p: U(cru('u', p), haste(p, 80, DESC, 300)))


@glifo('florin', 'ƒ', 10, 10)
def _(p):
    s, h = p.s, p.h
    t, f = 710 - h / 2, DESC + h / 2
    g = traco([(430, 664), ((400, 690), (380, t), (340, t)), ((270, t), (250, 640), (235, 540)), ((210, 330), (190, 150), (160, -20)), ((140, -140), (110, f), (40, f)), ((0, f), (-20, -186), (-40, -160))],
              [h * 1.2, h, s * .9, s * .9, h, h * 1.2])
    return U(g, ret(80, 400, 370, 400 + p.sf))


def no_circulo(p, g, cx):
    x0, y0, x1, y1 = g.bounds
    e = p.h * .72
    return U(anel(0, -10, 740, 730, e, e), mover(g, cx - (x0 + x1) / 2, 360 - (y0 + y1) / 2))


glifo('copyright', '©', 34, 34, .4)(lambda p: no_circulo(p, escalar(cru('C', com(REG, S=104, H=78)), .56), 364))
glifo('registered', '®', 34, 34, .4)(lambda p: no_circulo(p, escalar(cru('R', com(REG, S=104, H=78, sf=66, pj=50)), .54), 376))


@glifo('trademark', '™', 30, 30, .4)
def _(p):
    q = com(BOLD, S=130 + 24 * p.b, H=96 + 14 * p.b, sf=80, pj=40, b=0)
    return U(mover(escalar(cru('T', q), .5), 0, 360), mover(escalar(cru('M', q), .5), 300, 360))


def ordinal(nome):
    def f(p):
        q = com(p, s=132 + 34 * p.b, h=88 + 22 * p.b, sf=84, pj=44, b=.6)
        g = mover(escalar(cru('a', q) if nome == 'a' else redondo(q, 0), .6), 0, 424)
        x0, _, x1, _ = g.bounds
        return U(g, ret(x0 + 14, 320, x1 - 14, 320 + p.h * .8))
    return f


glifo('ordfeminine', 'ª', 26, 26, .4)(ordinal('a'))
glifo('ordmasculine', 'º', 28, 28, .4)(ordinal('o'))
