"""Primitivas de desenho: formas em polígono de alta resolução, arredondadas e convertidas em curvas."""
import math

import numpy as np
from shapely import affinity
from shapely.geometry import Polygon, box
from shapely.ops import unary_union


def ret(x0, y0, x1, y1):
    return box(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))


def pol(*pts):
    return Polygon(pts).buffer(0)


def elipse(cx, cy, rx, ry, n=2.0, passos=360):
    t = np.linspace(0, 2 * math.pi, passos, endpoint=False)
    c, s = np.cos(t), np.sin(t)
    x = cx + rx * np.sign(c) * abs(c) ** (2 / n)
    y = cy + ry * np.sign(s) * abs(s) ** (2 / n)
    return Polygon(np.c_[x, y]).buffer(0)


def anel(x0, y0, x1, y1, tx, ty, n=2.0):
    """Elipse vazada inscrita na caixa; tx é a espessura dos lados e ty a do topo e da base."""
    cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
    return elipse(cx, cy, rx, ry, n) - elipse(cx, cy, rx - tx, ry - ty, n)


def diag(x0, y0, x1, y1, w):
    """Diagonal entre duas alturas; w é a largura medida na horizontal, x é o centro."""
    h = w / 2
    return pol((x0 - h, y0), (x0 + h, y0), (x1 + h, y1), (x1 - h, y1))


def traco(p, larguras, passos=48):
    """Traço de espessura variável. p = [ponto, (c1, c2, ponto) | ponto, ...]; uma largura por nó."""
    eixo, larg = [], []
    a = np.array(p[0], float)
    for i, seg in enumerate(p[1:]):
        if isinstance(seg[0], (int, float)):
            d = np.array(seg, float)
            b, c = a + (d - a) / 3, a + (d - a) * 2 / 3
        else:
            b, c, d = (np.array(q, float) for q in seg)
        for t in np.linspace(0, 1, passos + 1):
            if i and t == 0:
                continue
            u = 1 - t
            f = u ** 3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t ** 3 * d
            v = u * u * (b - a) + 2 * u * t * (c - b) + t * t * (d - c)
            v = v / (np.hypot(*v) or 1)
            eixo.append((f, np.array([-v[1], v[0]])))
            larg.append(larguras[i] + (larguras[i + 1] - larguras[i]) * t * t * (3 - 2 * t))
        a = d
    e = [c + n * w / 2 for (c, n), w in zip(eixo, larg)]
    g = [c - n * w / 2 for (c, n), w in zip(eixo, larg)]
    partes = [Polygon([e[i], e[i + 1], g[i + 1], g[i]]) for i in range(len(e) - 1)]
    return unary_union([(q if q.is_valid else q.convex_hull).buffer(0.02) for q in partes])


def mover(g, dx=0, dy=0):
    return affinity.translate(g, dx, dy)


def espelhar(g, cx=0):
    return affinity.scale(g, -1, 1, origin=(cx, 0))


def girar(g, graus, cx, cy):
    return affinity.rotate(g, graus, origin=(cx, cy))


def escalar(g, sx, sy=None, origem=(0, 0)):
    return affinity.scale(g, sx, sy or sx, origin=origem)


def suavizar(g, concavo, convexo):
    """Arredonda os cantos internos (a ligação da serifa) e os externos, como nas letras do logotipo."""
    k = dict(quad_segs=20)
    if concavo:
        g = g.buffer(concavo, **k).buffer(-concavo, **k)
    if convexo:
        g = g.buffer(-convexo, **k).buffer(convexo, **k)
    return g


def aneis(g):
    """Contornos da forma na orientação TrueType: externo horário, interno anti-horário."""
    r = []
    partes = [g] if g.geom_type == 'Polygon' else [p for p in g.geoms if p.geom_type == 'Polygon']
    for p in partes:
        if p.area < 30:
            continue
        e = list(p.exterior.coords)
        r.append(e[::-1] if p.exterior.is_ccw else e)
        for i in p.interiors:
            if Polygon(i).area > 12:
                c = list(i.coords)
                r.append(c if i.is_ccw else c[::-1])
    return r


# ---------- de polígono para curva (mínimos quadrados, Schneider) ----------

def _unit(v):
    n = math.hypot(*v)
    return v / n if n else v


def _ajusta(P, t0, t1, tol, prof=0):
    n = len(P)
    comp = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    L = comp[-1]
    if n == 2 or L < 0.8:
        return [(P[0], P[0] + t0 * L / 3, P[-1] + t1 * L / 3, P[-1])]
    u = comp / L
    for _ in range(12):
        b0, b1, b2, b3 = (1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3
        A1, A2 = b1[:, None] * t0, b2[:, None] * t1
        R = P - ((b0 + b1)[:, None] * P[0] + (b2 + b3)[:, None] * P[-1])
        M = np.array([[(A1 * A1).sum(), (A1 * A2).sum()], [(A1 * A2).sum(), (A2 * A2).sum()]])
        try:
            a = np.linalg.solve(M, np.array([(A1 * R).sum(), (A2 * R).sum()]))
        except np.linalg.LinAlgError:
            a = np.array([L / 3, L / 3])
        if a.min() < L * 0.02 or a.max() > L * 1.5:
            a = np.array([L / 3, L / 3])
        c = np.array([P[0], P[0] + t0 * a[0], P[-1] + t1 * a[1], P[-1]])
        Q = b0[:, None] * c[0] + b1[:, None] * c[1] + b2[:, None] * c[2] + b3[:, None] * c[3]
        erro = np.hypot(*(Q - P).T)
        D = 3 * (((1 - u) ** 2)[:, None] * (c[1] - c[0]) + 2 * (u * (1 - u))[:, None] * (c[2] - c[1]) + (u ** 2)[:, None] * (c[3] - c[2]))
        u = np.clip(u - ((Q - P) * D).sum(1) / np.maximum((D * D).sum(1), 1e-6), 0, 1)
        u = np.maximum.accumulate(u)
        u[0], u[-1] = 0, 1
    if erro.max() <= tol or n < 5 or prof > 7:
        return [tuple(c)]
    m = min(max(int(erro.argmax()), 2), n - 3)
    tg = _unit(P[m - 1] - P[m + 1])
    return _ajusta(P[:m + 1], t0, tg, tol, prof + 1) + _ajusta(P[m:], -tg, t1, tol, prof + 1)


def _sem_colineares(P):
    while len(P) > 4:
        d0, d1 = P - np.roll(P, 1, 0), np.roll(P, -1, 0) - P
        base = np.maximum(np.hypot(*(d0 + d1).T), 1e-6)
        fora = (abs(d0[:, 0] * d1[:, 1] - d0[:, 1] * d1[:, 0]) / base < 0.012) & ((d0 * d1).sum(1) > 0)
        k, ult = np.ones(len(P), bool), False
        for i in range(len(P)):
            ult = bool(fora[i]) and not ult
            k[i] = not ult
        if k.all():
            break
        P = P[k]
    return P


def curvas(pts, tol=0.7, minimo=9, reta=2.2, canto=38):
    """Ponto inicial e segmentos [('L', p) | ('C', c1, c2, p)] que descrevem o contorno fechado."""
    P = np.array(pts, float)
    P = P[np.hypot(*(P - np.roll(P, 1, 0)).T) > 0.05]
    P = _sem_colineares(P)
    n = len(P)
    E = np.roll(P, -1, 0) - P
    C = np.hypot(*E.T)
    ca, cp = np.roll(C, 1), np.roll(C, -1)
    linha = ((C > minimo) & (C > reta * np.minimum(ca, cp)) & (C > 1.6 * np.maximum(ca, cp))) | (C > 70)
    d = E / C[:, None]
    ang = np.degrees(np.arccos(np.clip((np.roll(d, 1, 0) * d).sum(1), -1, 1)))
    linha |= (C > 9) & ((ang > canto) | (np.roll(ang, -1) > canto))
    quebra = {}  # índice -> tangentes de chegada (para trás) e de saída
    for i in range(n):
        ant, dep = d[i - 1], d[i]
        if ang[i] > canto or (linha[i - 1] and linha[i]):
            quebra[i] = (-ant, dep)
        elif linha[i]:
            quebra[i] = (-dep, dep)
        elif linha[i - 1]:
            quebra[i] = (-ant, ant)
        else:
            for e in (0, 1):
                if ant[e] * dep[e] < 0:
                    t = np.zeros(2)
                    t[1 - e] = np.sign(dep[1 - e])
                    quebra[i] = (-t, t)
    if not quebra:
        quebra[0] = (-d[0], d[0])
    ks = sorted(quebra)
    saida = []
    for a, b in zip(ks, ks[1:] + [ks[0] + n]):
        if b - a == 1 and linha[a]:
            saida.append(('L', P[b % n]))
            continue
        trecho = P[[j % n for j in range(a, b + 1)]]
        for _, c1, c2, p in _ajusta(trecho, quebra[a][1], quebra[b % n][0], tol):
            saida.append(('C', c1, c2, p))
    return P[ks[0]], saida
