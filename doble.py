#!/usr/bin/env python3
"""Doble péndulo: dos copias que empiezan a 1e-9 rad una de otra. Mide cuándo se separan y dibuja las dos puntas."""
import math, sys  # numpy se importa solo al dibujar: --pagina no lo necesita

g = 9.81
def f(s):
    a1, a2, w1, w2 = s
    d = a1 - a2
    den = 3 - math.cos(2 * d)
    dw1 = (-g*3*math.sin(a1) - g*math.sin(a1-2*a2) - 2*math.sin(d)*(w2*w2 + w1*w1*math.cos(d))) / den
    dw2 = (2*math.sin(d)*(2*w1*w1 + 2*g*math.cos(a1) + w2*w2*math.cos(d))) / den
    return np.array([w1, w2, dw1, dw2])

def rk4(s, h):
    k1 = f(s); k2 = f(s+h/2*k1); k3 = f(s+h/2*k2); k4 = f(s+h*k3)
    return s + h/6*(k1+2*k2+2*k3+k4)

def energia(s):
    a1, a2, w1, w2 = s
    T = w1*w1 + w2*w2/2 + w1*w2*math.cos(a1-a2)
    V = -g*(2*math.cos(a1) + math.cos(a2))
    return T + V

def correr(eps=1e-9, T=30.0, h=0.002):
    A = np.array([2.0, 1.2, 0, 0]); B = A + np.array([eps, 0, 0, 0])
    n = int(T/h); ta, tb, sep, e0 = [], [], [], energia(A)
    for i in range(n):
        A = rk4(A, h); B = rk4(B, h)
        if i % 5 == 0:
            ta.append((math.sin(A[0])+math.sin(A[1]), -math.cos(A[0])-math.cos(A[1])))
            tb.append((math.sin(B[0])+math.sin(B[1]), -math.cos(B[0])-math.cos(B[1])))
            sep.append(math.hypot(A[0]-B[0], A[1]-B[1]))
    return np.array(ta), np.array(tb), np.array(sep), abs(energia(A)-e0)/abs(e0), h*5

if __name__ == "__main__" and "--pagina" in sys.argv:
    import json, pathlib
    print(json.dumps({"titulo": "doble", "subtitulo": "dos péndulos que empiezan a una milmillonésima",
        "bloques": [{"lienzo": {"archivo": str(pathlib.Path(__file__).resolve().parent / "app.html"), "alto": "lleno"}}]}))
elif __name__ == "__main__":
    import numpy as np
    ta, tb, sep, drift, dt = correr()
    t = np.arange(len(sep))*dt
    print("deriva de energía relativa", drift)
    for lvl in (1e-6, 1e-3, 1e-1, 1):
        i = np.argmax(sep > lvl); print(f"separación > {lvl:g} en t = {t[i]:.2f} s" if sep.max()>lvl else f"nunca {lvl}")
    m = (t > 2) & (t < 12)
    lam = np.polyfit(t[m], np.log(sep[m]), 1)[0]
    print("pendiente log(sep) entre 2 y 12 s:", lam, "1/s")
    # figura
    W = 900; sx = 150
    def path(p, c):
        pts = " ".join(f"{450+x*sx/1.0:.1f},{300+y*sx/1.0:.1f}" for x, y in p[::2])
        return f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="0.8" stroke-opacity="0.7"/>'
    # tramo de 0 a 30s, partido en segmentos coloreados por tiempo
    segs = []
    N = len(ta); K = 30
    for k in range(K):
        a, b = k*N//K, (k+1)*N//K + 1
        hue = 210 - 210*k/K
        segs.append(path(ta[a:b], f"hsl({hue:.0f},60%,35%)"))
    sep_pts = " ".join(f"{40+i/len(sep)*820:.1f},{880-(math.log10(max(s,1e-12))+10)/10*250:.1f}" for i, s in enumerate(sep[::10]) for _ in [0])
    sep_pts = " ".join(f"{40+(i*10)/len(sep)*820:.1f},{880-(math.log10(max(s,1e-12))+10)/10*250:.1f}" for i, s in enumerate(sep[::10]))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 900" width="900" height="900">
<rect width="900" height="900" fill="#f4efe6"/>
{"".join(segs)}
{path(tb, "#c0392b").replace('stroke-opacity="0.7"','stroke-opacity="0.35"')}
<line x1="40" y1="880" x2="860" y2="880" stroke="#444"/><line x1="40" y1="630" x2="40" y2="880" stroke="#444"/>
<polyline points="{sep_pts}" fill="none" stroke="#222" stroke-width="1.5"/>
<text x="48" y="648" font-size="12" font-family="monospace" fill="#444">log10 separación (1e-10 abajo, 1 arriba), 0–30 s</text>
</svg>'''
    open("doble.svg", "w").write(svg)
