"""Gera a família Op.0006 em TTF e WOFF2.

    uv run --with fonttools,brotli,shapely,numpy python gerar.py [pasta de saída]
"""
import os
import sys
import unicodedata

from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.basePen import BasePen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables.ttProgram import Program

import geometria as geo
import letras as L
from geometria import Polygon, unary_union

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, '..', 'fonts')
VERSAO = '1.001'
FAMILIA = 'Op.0006'
ASC, DESC = 950, -300
COPYRIGHT = ('Copyright 2026 The Op.0006 Project Authors (https://github.com/Josuebvr/opificio). '
             'Algarismos derivados de IBM Plex Mono, Copyright 2017 IBM Corp. with Reserved Font Name "Plex".')

ALG = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine']

COMPOSTOS = {
    'grave': 'aeiouAEIOU', 'acute': 'aeiouyAEIOUY', 'circumflex': 'aeiouAEIOU', 'tilde': 'anoANO',
    'dieresis': 'aeiouyAEIOUY', 'ring': 'aA', 'caron': 'szcSZC', 'cedilla': 'cC',
}
COMB = {'grave': '\u0300', 'acute': '\u0301', 'circumflex': '\u0302', 'tilde': '\u0303', 'dieresis': '\u0308', 'ring': '\u030a', 'caron': '\u030c', 'cedilla': '\u0327'}
SOLTOS = {'grave': '`', 'acute': '´', 'circumflex': 'ˆ', 'tilde': '˜', 'dieresis': '¨', 'ring': '˚', 'caron': 'ˇ', 'cedilla': '¸'}
# quanto o acento se afasta do meio da letra
EIXO = {'a': -6, 'e': 4, 'c': 8, 'C': 14, 'A': 6, 'E': 14, 's': 4, 'S': 4, 'U': 8, 'N': 6, 'y': 6, 'u': -8, 'n': 4, 'Z': 4}


class Pontos(BasePen):
    """Contornos com as curvas transformadas em muitos pontos."""
    def __init__(self, gs):
        super().__init__(gs)
        self.c = []

    def _moveTo(self, p):
        self.c.append([p])

    def _lineTo(self, p):
        self.c[-1].append(p)

    def _curveToOne(self, a, b, c):
        o = self.c[-1][-1]
        for k in range(1, 33):
            t = k / 32
            u = 1 - t
            self.c[-1].append(tuple(u ** 3 * o[i] + 3 * u * u * t * a[i] + 3 * u * t * t * b[i] + t ** 3 * c[i] for i in (0, 1)))


def algarismos(p):
    """Algarismos do IBM Plex Mono com a espessura ajustada à das letras: +8 no Regular, -2 no Bold."""
    f = TTFont(os.path.join(AQUI, 'origem', f'ibm-plex-mono-latin-{700 if p.b else 400}-normal.woff2'))
    gs, cm, r = f.getGlyphSet(), f.getBestCmap(), {}
    for i, g in enumerate(ALG):
        pen = Pontos(gs)
        gs[cm[ord(str(i))]].draw(pen)
        cs = [c for c in pen.c if len(c) > 2]
        if i == 0:  # o ponto do zero é um círculo, como no desenho original
            cs.remove(min(cs, key=lambda c: Polygon(c).area))
        z = forma(cs).buffer(-2 if p.b else 8, quad_segs=16)
        r[g] = geo.aneis(z if i else z | geo.elipse(300, 349, *(56, 56) if p.b else (66, 66)))
    return r


def agudo_original(peso):
    """O acento do "í" do logotipo, que serve a todas as letras."""
    f = TTFont(os.path.join(AQUI, 'origem', f'Op0005-{peso}.ttf'))
    c, fim, _ = f['glyf']['iacute'].getCoordinates(f['glyf'])
    c, i = list(c), fim[0] + 1
    return max(c[:i], c[i:], key=lambda k: max(y for _, y in k))


def desenhar(contornos, dx=0, tol=.7, minimo=9):
    tt = TTGlyphPen(None)
    pen = Cu2QuPen(tt, 0.6)
    for pts in contornos:
        ini, segs = geo.curvas(pts, tol, minimo)

        def q(v):
            return round(v[0] + dx), round(v[1])
        inicio = atual = q(ini)
        pen.moveTo(inicio)
        for k, s in enumerate(segs):
            fim = q(s[-1])
            if fim == atual or (s[0] == 'L' and k == len(segs) - 1):
                pass
            elif s[0] == 'L':
                pen.lineTo(fim)
            else:
                pen.curveTo((s[1][0] + dx, s[1][1]), (s[2][0] + dx, s[2][1]), fim)
            atual = fim
        pen.closePath()
    return tt.glyph()


def caixa(cs):
    xs = [x for c in cs for x, _ in c]
    return min(xs), max(xs)


def forma(contornos):
    """Contornos soltos -> uma forma só, com os vazados subtraídos."""
    ps = sorted((Polygon(c).buffer(0) for c in contornos), key=lambda z: -z.area)
    g = ps[0]
    for z in ps[1:]:
        g = g - z if g.contains(z.representative_point()) else g | z
    return g


def gerar(p):
    b = p.b
    glifos, larg, cmap, formas = {}, {}, {}, {}

    def por(nome, uni, cs, le, ld, tol=.7, fixo=None, minimo=9):
        x0, x1 = caixa(cs)
        dx = 0 if fixo else round(le + p.lat - x0)
        larg[nome] = fixo or round(x1 - x0 + le + ld + 2 * p.lat)
        glifos[nome] = desenhar(cs, dx, tol, minimo)
        formas[nome] = (x0 + dx, x1 + dx)
        if uni:
            cmap[ord(uni)] = nome

    def vazio(nome, w, *unis):
        glifos[nome], larg[nome] = TTGlyphPen(None).glyph(), w
        cmap.update({u: nome for u in unis})

    por('.notdef', None, geo.aneis(geo.ret(60, 0, 440, 720) - geo.ret(116, 56, 384, 664)), 0, 0, fixo=500)
    vazio('space', 236 - 6 * b, 0x20, 0xA0)
    vazio('figurespace', 600, 0x2007)

    alg = algarismos(p)
    for i, g in enumerate(ALG):
        por(g, str(i), alg[g], 0, 0, fixo=600)

    for nome, (uni, f, e, d, rc) in L.G.items():
        cs = geo.aneis(geo.suavizar(f(p), p.rc * rc, p.rv))
        por(nome, uni, cs, *((0, 0) if e == L.TAB else (e, d)), fixo=600 if e == L.TAB else None)

    # sobrescritos e frações: algarismos reduzidos, engrossados para manter a cor do texto
    def mini(i, dx, dy):
        return geo.mover(geo.escalar(forma(alg[ALG[i]]).buffer(4 if b else 11, quad_segs=12), .56), dx, dy)
    for i, nome, u in [(1, 'onesuperior', '¹'), (2, 'twosuperior', '²'), (3, 'threesuperior', '³')]:
        por(nome, u, geo.aneis(mini(i, 0, 324)), 30, 30, minimo=4)
    for x, y, nome, u in [(1, 4, 'onequarter', '¼'), (1, 2, 'onehalf', '½'), (3, 4, 'threequarters', '¾')]:
        por(nome, u, geo.aneis(unary_union([mini(x, 0, 324), geo.diag(280, -10, 590, 730, p.h * .9), mini(y, 530, 0)])), 30, 30, minimo=4)
    por('fraction', '⁄', geo.aneis(geo.diag(0, -10, 310, 730, p.h * .9)), -60, -60)

    # acentos: o agudo é o do "í" do logotipo, e o grave é o seu espelho
    agudo = agudo_original(p.nome)
    marcas = {'acutecomb': [agudo], 'gravecomb': [[(-x, y) for x, y in agudo][::-1]]}
    marcas |= {a: geo.aneis(geo.suavizar(f(p), p.rc * .4, p.rv * .8)) for a, f in L.ACENTOS.items()}
    for a, cs in marcas.items():
        x0, x1 = caixa(cs)
        m = 0 if a == 'cedillacomb' else (x0 + x1) / 2
        glifos[a], larg[a], formas[a] = desenhar(cs, -m, .8), 0, (x0 - m, x1 - m)
        cmap[ord(COMB[a[:-4]])] = a

    def compor(nome, uni, w, *partes):
        tt = TTGlyphPen(dict.fromkeys(glifos))
        for g, dx, dy in partes:
            tt.addComponent(g, (1, 0, 0, 1, round(dx), round(dy)))
        glifos[nome], larg[nome] = tt.glyph(), round(w)
        cmap[ord(uni)] = nome

    for nome, u in SOLTOS.items():
        x0, x1 = formas[nome + 'comb']
        compor(nome, u, x1 - x0 + 80, (nome + 'comb', 40 - x0, 0))
    haste_i = formas['dotlessi'][0] + 62 + p.s / 2
    for ac, bases in COMPOSTOS.items():
        for c in bases:
            base = 'dotlessi' if c == 'i' else c
            m = haste_i if c == 'i' else sum(formas[c]) / 2 + EIXO.get(c, 0)
            m += {'acute': 1, 'grave': -1}.get(ac, 0) * (44 if c == 'i' else 24)
            dy = 0 if ac == 'cedilla' or c.islower() else 176 - 6 * b if ac == 'ring' else 206
            ar = 26 if c == 'i' and ac in ('circumflex', 'dieresis') else 0  # o acento é mais largo que o i
            compor(c + ac, unicodedata.normalize('NFC', c + COMB[ac]), larg[base] + 2 * ar, (base, ar, 0), (ac + 'comb', m + ar, dy))
    por('pingo', None, geo.aneis(L.ponto(p, 0, 580 - 4 * b)), 0, 0)
    compor('j', 'j', larg['dotlessj'], ('dotlessj', 0, 0), ('pingo', formas['dotlessj'][1] - p.s / 2 - sum(formas['pingo']) / 2, 0))

    primeiro = {}
    for u, g in cmap.items():
        primeiro[g] = min(u, primeiro.get(g, u))
    ordem = ['.notdef', 'space'] + sorted(set(glifos) - {'.notdef', 'space'}, key=lambda g: (primeiro.get(g, 1 << 20), g))

    ps = f'Op0006-{p.nome}'
    fb = FontBuilder(1000, isTTF=True)
    fb.setupGlyphOrder(ordem)
    fb.setupCharacterMap(cmap)
    fb.setupGlyf(glifos)
    gt = fb.font['glyf']
    for g in ordem:
        gt[g].recalcBounds(gt)
    fb.setupHorizontalMetrics({g: (larg[g], getattr(gt[g], 'xMin', 0)) for g in ordem})
    fb.setupHorizontalHeader(ascent=ASC, descent=DESC, lineGap=0)
    fb.setupNameTable({
        'copyright': COPYRIGHT, 'familyName': FAMILIA, 'styleName': p.nome, 'uniqueFontIdentifier': f'{VERSAO};OPIF;{ps}', 'fullName': f'{FAMILIA} {p.nome}',
        'version': f'Version {VERSAO}', 'psName': ps, 'manufacturer': 'Opifício', 'designer': 'Opifício',
        'description': 'Fonte oficial do Opifício, registrada no catálogo como a obra Op. 0006.', 'vendorURL': 'https://josuebvr.github.io/opificio/',
        'licenseDescription': 'This Font Software is licensed under the SIL Open Font License, Version 1.1. This license is available with a FAQ at: https://openfontlicense.org',
        'licenseInfoURL': 'https://openfontlicense.org',
    }, mac=False)
    comuns = [w for w in larg.values() if w]
    fb.setupOS2(version=4, sTypoAscender=ASC, sTypoDescender=DESC, sTypoLineGap=0, usWinAscent=ASC, usWinDescent=-DESC, sxHeight=500, sCapHeight=720,
                usWeightClass=700 if b else 400, usWidthClass=5, fsSelection=(0x20 if b else 0x40) | 0x80, fsType=0, achVendID='OPIF', ulCodePageRange1=1,
                yStrikeoutPosition=270, yStrikeoutSize=p.h, xAvgCharWidth=round(sum(comuns) / len(comuns)))
    fb.font['OS/2'].recalcUnicodeRanges(fb.font)
    fb.setupPost(underlinePosition=-120, underlineThickness=p.h, isFixedPitch=0)
    f = fb.font
    f['head'].macStyle = b
    f['head'].fontRevision = float(VERSAO)
    f['head'].flags |= 1 << 3
    # sem hinting: pede suavização em todos os tamanhos
    f['gasp'] = newTable('gasp')
    f['gasp'].version, f['gasp'].gaspRange = 1, {65535: 15}
    f['prep'] = newTable('prep')
    f['prep'].program = Program()
    f['prep'].program.fromBytecode(bytes([0xB8, 0x01, 0xFF, 0x85, 0xB0, 0x04, 0x8D]))
    addOpenTypeFeaturesFromString(f, kerning(p, f))

    os.makedirs(SAIDA, exist_ok=True)
    destino = os.path.join(SAIDA, ps)
    f.save(destino + '.ttf')
    w = TTFont(destino + '.ttf')
    w.flavor = 'woff2'
    w.save(destino + '.woff2')
    print(p.nome, len(ordem), 'glifos,', len(cmap), 'caracteres')


# ---------- kerning ----------
# "X*" inclui as versões acentuadas de X.
ANTES = {
    'A': 'A*', 'T': 'T', 'V': 'V', 'W': 'W', 'Y': 'Y*', 'L': 'L Lslash', 'P': 'P', 'F': 'F', 'R': 'R', 'K': 'K', 'D': 'D Eth Q Oslash O*', 'r': 'r', 'f': 'f', 'v': 'v w y*',
    'k': 'k x', 'o': 'b p ae oe oslash thorn o* e*', 'n': 'h m n*', 'a': 'a*', 'pt': 'period comma ellipsis quotesinglbase quotedblbase',
    'asp': 'quoteleft quotedblleft quotesingle quotedbl', 'aspd': 'quoteright quotedblright', 'hif': 'hyphen endash emdash',
}
DEPOIS = {
    'A': 'A* AE', 'T': 'T', 'V': 'V W', 'Y': 'Y*', 'O': 'C* G Q OE Oslash O*', 'o': 'd g q ae oe oslash eth o* e* c*', 'a': 'a*', 'n': 'm r p n*', 'u': 'u*', 's': 's*', 'v': 'v w y*', 't': 't', 'f': 'f',
    'pt': 'period comma ellipsis quotesinglbase quotedblbase', 'asp': 'quoteright quotedblright quotesingle quotedbl', 'aspe': 'quoteleft quotedblleft', 'hif': 'hyphen endash emdash',
}
PARES = {
    'A': dict(T=-60, V=-64, Y=-70, O=-18, v=-30, asp=-70, aspe=-70, t=-14),
    'T': dict(A=-60, o=-64, a=-60, n=-36, u=-36, s=-58, v=-36, pt=-90, hif=-70, O=-14),
    'V': dict(A=-64, o=-44, a=-42, n=-22, u=-20, s=-36, pt=-100, hif=-36, O=-16),
    'W': dict(A=-50, o=-32, a=-30, n=-14, u=-12, s=-26, pt=-76, hif=-24, O=-10),
    'Y': dict(A=-70, o=-66, a=-62, n=-38, u=-36, s=-56, pt=-100, hif=-70, O=-22),
    'L': dict(T=-66, V=-62, Y=-70, O=-14, v=-34, asp=-90, aspe=-90),
    'P': dict(A=-64, o=-14, a=-12, pt=-110, hif=-14),
    'F': dict(A=-56, o=-22, a=-26, pt=-100, s=-16),
    'R': dict(T=-14, V=-14, Y=-20, O=-8),
    'K': dict(O=-24, o=-16, v=-26),
    'D': dict(A=-20, T=-12, V=-16, Y=-24, pt=-20),
    'r': dict(o=-10, a=-8, pt=-66, hif=-14, v=8, t=6),
    'f': dict(o=-64, a=-56, n=-44, u=-44, s=-58, v=-36, t=-36, f=-36, asp=46, aspe=30, pt=-70, hif=-60),
    'v': dict(o=-12, a=-10, pt=-56, s=-6),
    'k': dict(o=-14, hif=-14),
    'o': dict(v=-10, asp=-20),
    'n': dict(asp=-16, v=-6),
    'a': dict(v=-8, asp=-16),
    'pt': dict(asp=-60, aspe=-60, T=-90, V=-96, Y=-96, v=-50, O=-20),
    'asp': dict(A=-70, o=-20),
    'aspd': dict(s=-20, A=-60),
    'hif': dict(T=-70, V=-36, Y=-70, A=-14),
}
# Espaço entre as letras do logotipo, medido nos SVGs da marca (em relação à largura fixa de 600).
LOGOTIPO = ['O', 'p', 'i', 'f', 'iacute', 'c', 'i', 'o']
MEDIDAS = {'Regular': [-.004, -.148, -.293, -.337, -.21, -.229, -.204], 'Bold': [-.011, -.125, -.27, -.314, -.187, -.218, -.181]}


def kerning(p, f):
    nomes = set(f.getGlyphOrder())

    def classes(tabela, prefixo):
        vistos, t = set(), []
        for k, v in tabela.items():
            r = []
            for g in v.split():
                r += [g[:-1]] + [g[:-1] + a for a in COMPOSTOS if g[:-1] + a in nomes] if g[-1] == '*' else [g]
            assert not vistos & set(r), (k, vistos & set(r))
            vistos |= set(r)
            t.append(f'@{prefixo}_{k} = [{" ".join(r)}];')
        return t

    t = ['languagesystem DFLT dflt;', 'languagesystem latn dflt;', *classes(ANTES, 'e'), *classes(DEPOIS, 'd'), 'feature kern {']
    antigo, novo = TTFont(os.path.join(AQUI, 'origem', f'Op0005-{p.nome}.ttf'))['hmtx'], f['hmtx']
    pares = {}
    for x, y, k in zip(LOGOTIPO, LOGOTIPO[1:], MEDIDAS[p.nome]):
        nx, ny = ('dotlessi' if g == 'iacute' else g for g in (x, y))
        entre_bordas = 600 + k * 1000 + antigo[y][1] - antigo[x][1]
        pares[x, y] = round(entre_bordas - (novo[x][0] - novo[nx][1] + novo[ny][1]))
    print('  logotipo:', pares)
    t += [f'  pos {x} {y} {v};' for (x, y), v in pares.items() if v]
    t += [f'  pos f {c} {pares["f", "iacute"]};' for c in ('igrave', 'icircumflex', 'idieresis')]
    # texto corrido: 'oficina', 'final', 'fluido'
    t += [f'  pos f {c} -44;' for c in ('i', 'l', 'h', 'k', 'b', 'j')]
    t += [f'  pos @e_{x} @d_{y} {v};' for x, m in PARES.items() for y, v in m.items()]
    return '\n'.join(t + ['} kern;'])


if __name__ == '__main__':
    for peso in (L.REG, L.BOLD):
        gerar(peso)
