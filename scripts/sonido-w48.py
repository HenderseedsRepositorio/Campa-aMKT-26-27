#!/usr/bin/env python3
"""
Sonido de las piezas W48–W50 (maíz tardío, Recorrida, El viernes): banda sintetizada acá mismo, sin música de terceros
(no hay derechos que pagar ni riesgo de que Instagram silencie el video).

Qué genera, por pieza:
  - una base a 100 BPM (pulso cada 0,6 s desde 0,3 s): pad de acordes G – Em – C – D – G, bajo y bombo suave;
  - los efectos sincronizados con la animación: golpes de sello, birome, barridos de cámara, escaneo,
    pops de chat, campanita del cierre.
Los tiempos salen de los HTML (docs/placas/2026-W48-*.html). Si se cambia una animación, se ajusta acá.

Uso (después de `npm run videos -- 2026-W48`, que deja los MP4 mudos):
    python3 scripts/sonido-w48.py            # todas las piezas
    python3 scripts/sonido-w48.py sello      # solo las que contengan "sello"
Requiere numpy y ffmpeg. Reemplaza el audio mudo del MP4 y normaliza a -14 LUFS (lo que usa Instagram).
"""
import math, os, subprocess, sys, tempfile, wave
import numpy as np

SR = 44100
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VIDEO = os.path.join(RAIZ, 'docs/placas/video')
rng = np.random.default_rng(26)

# ───────────────────────── utilidades ─────────────────────────
def T(d): return np.arange(int(d * SR)) / SR

def filtro(x, lo=None, hi=None):
    """Pasa-banda por FFT con bordes suaves (sirve para ruidos cortos)."""
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); m = np.ones_like(f)
    if lo: m *= 1 / (1 + (lo / np.maximum(f, 1)) ** 4)
    if hi: m *= 1 / (1 + (f / hi) ** 4)
    return np.fft.irfft(X * m, len(x))

def ruido(d): return rng.standard_normal(int(d * SR))

class Mezcla:
    def __init__(self, dur):
        self.n = int(dur * SR); self.L = np.zeros(self.n); self.R = np.zeros(self.n); self.dur = dur
    def add(self, t0, sig, g=1.0, pan=0.0):
        i = int(t0 * SR)
        if i >= self.n or i + len(sig) <= 0: return
        if i < 0: sig = sig[-i:]; i = 0
        sig = sig[: self.n - i]
        a = (pan + 1) * math.pi / 4
        self.L[i:i + len(sig)] += sig * g * math.cos(a); self.R[i:i + len(sig)] += sig * g * math.sin(a)

# ───────────────────────── sonidos ─────────────────────────
def bombo():
    t = T(.38); f = 44 + 78 * np.exp(-t / .028)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .13)
    clic = filtro(ruido(.38), 2500) * np.exp(-t / .003) * .25
    return s + clic

def sello():
    """Golpe de sello de goma sobre papel: cuerpo grave + chasquido + papel + madera + sala."""
    t = T(.6)
    f = 52 + 120 * np.exp(-t / .018)
    cuerpo = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .085)
    chasq = filtro(ruido(.6), 700, 5000) * np.exp(-t / .022) * .55
    papel = filtro(ruido(.6), 2500, 9000) * np.exp(-t / .07) * .16
    madera = np.sin(2 * np.pi * 1650 * t) * np.exp(-t / .007) * .22
    s = cuerpo + chasq + papel + madera
    sala = np.zeros_like(s)
    for d, g in ((.045, .28), (.09, .14), (.15, .06)):
        k = int(d * SR); sala[k:] += s[:-k] * g
    return (s + filtro(sala, 200, 4000)) * .9

def hat():
    t = T(.08); return filtro(ruido(.08), 6500) * np.exp(-t / .018)

def pad(notas, d, ataque=.5, caida=.9):
    t = T(d); s = np.zeros_like(t)
    for f in notas:
        for det in (-.0035, 0, .0035):
            s += np.sin(2 * np.pi * f * (1 + det) * t) + .22 * np.sin(2 * np.pi * 2 * f * (1 + det) * t)
    env = np.minimum(1, t / ataque) * np.minimum(1, np.maximum(0, (d - t)) / caida)
    trem = 1 + .06 * np.sin(2 * np.pi * .9 * t)
    return s * env * trem / (len(notas) * 3)

def bajo(f, d):
    t = T(d); env = np.minimum(1, t / .01) * (0.55 + .45 * np.exp(-t / .25)) * np.minimum(1, (d - t) / .08)
    return (np.sin(2 * np.pi * f * t) + .28 * np.sin(2 * np.pi * 2 * f * t)) * env

def subida(d):
    t = T(d); f = 180 * (6 ** (t / d))
    tono = np.sin(2 * np.pi * np.cumsum(f) / SR) * .25
    air = filtro(ruido(d), 1500) * .6
    return (tono + air) * (t / d) ** 2.2

def barrido(d, lo=250, hi=3500):
    t = T(d); s = filtro(ruido(d), lo, hi)
    return s * np.sin(np.pi * t / d) ** 2

def blip(f=1320):
    t = T(.22); return (np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * 2 * f * t)) * np.exp(-t / .05)

def pop(f0=520):
    t = T(.14); f = f0 * (1 + .6 * (1 - np.exp(-t / .02)))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .045)

def clic():
    t = T(.05); return filtro(ruido(.05), 1500, 7000) * np.exp(-t / .006)

def birome(d):
    t = T(d); s = filtro(ruido(d), 2200, 7000)
    trazos = np.zeros_like(t)
    for c in np.arange(0, d, d / 9):
        trazos += np.exp(-((t - c - rng.uniform(0, .04)) / .035) ** 2)
    return s * trazos * .5

def escaneo(d):
    t = T(d); f = 400 + 900 * t / d
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * .25 + filtro(ruido(d), 3000, 8000) * .07) * np.sin(np.pi * t / d) ** 1.5

def campana():
    t = T(2.2); s = np.zeros_like(t)
    for f, dec, a in ((784, 1.1, .32), (784 * 2.76, .45, .12), (784 * 5.4, .2, .05), (1175, .9, .18)):
        s += np.sin(2 * np.pi * f * t) * np.exp(-t / dec) * a
    return s

# ───────────────────────── base musical (100 BPM) ─────────────────────────
G = dict(bajo=98.0, pad=(196.0, 246.9, 293.7))
Em = dict(bajo=82.4, pad=(164.8, 196.0, 246.9))
C = dict(bajo=65.4, pad=(196.0, 261.6, 329.6))
D = dict(bajo=73.4, pad=(146.8, 185.0, 220.0))
COMPASES = [(0.0, 2.7, G), (2.7, 5.1, Em), (5.1, 7.5, C), (7.5, 8.7, D)]

def base(m, fin_ritmo, con_bombo=True, suave=False, g_ritmo=1.0):
    """g_ritmo baja bombo y bajo cuando el protagonista es otro golpe (los sellos)."""
    g = .55 if suave else 1.0
    comp = COMPASES + [(8.7, m.dur, G)]
    for a, b, ch in comp:
        if a >= m.dur: break
        b = min(b, m.dur)
        m.add(a, pad(ch['pad'], b - a + .5), .55 * g)
        for k, x in enumerate(np.arange(max(a, .3), b, 1.2)):
            m.add(x, bajo(ch['bajo'] * (1 if k % 2 == 0 else 2), .5), .32 * g * g_ritmo)
    beat = .3
    while beat < fin_ritmo:
        n = round((beat - .3) / .6)
        if con_bombo and n % 2 == 0: m.add(beat, bombo(), .5 * g * g_ritmo)
        m.add(beat + .3, hat(), .10 * g, pan=.25)
        beat += .6
    # fundido final
    k = int(1.3 * SR); env = np.linspace(1, 0, k)
    m.L[-k:] *= env; m.R[-k:] *= env

# ───────────────────────── piezas ─────────────────────────
def sellos_reel(m):
    base(m, 8.6, g_ritmo=.4)
    m.add(0, barrido(.6, 1500, 8000), .25)                       # papel
    for i, t in enumerate((.9, 2.1, 3.3, 4.5)): m.add(t - .005, sello(), 1.6, pan=(-.2, .2)[i % 2])
    m.add(5.1, birome(.9), .9, pan=.3)
    m.add(7.3, subida(1.35), .45)
    m.add(7.9, barrido(.45, 400, 6000), .45)
    m.add(8.695, sello(), 1.9); m.add(8.72, campana(), .5)
    m.add(9.12, blip(990), .25)

def sellos_historia(m):
    base(m, 4.2, g_ritmo=.4)
    m.add(0, barrido(.6, 1500, 8000), .25)
    for i, t in enumerate((.9, 1.5, 2.7, 3.3)): m.add(t - .005, sello(), 1.6, pan=(-.2, .2)[i % 2])
    m.add(1.8, birome(.9), .85, pan=.3); m.add(3.6, birome(.7), .85, pan=-.3)
    m.add(4.2, campana(), .5); m.add(4.5, blip(990), .25)

def mapa_reel(m, foco):
    base(m, 9.0)
    m.add(.15, escaneo(1.9), .55)
    for t in (.35, .75): m.add(t, blip(1500), .25)
    for t in (.95, 1.25): m.add(t, pop(700), .35)
    m.add(2.25, barrido(1.15, 200, 2500), .6, pan=-.3)          # la cámara vuela al primer lote
    m.add(2.8, pop(560), .35); m.add(3.0, barrido(.5, 600, 5000), .3)
    m.add(4.1, sello(), 1.4)                                      # sello de la etiqueta
    malezas = 2.9 if foco == '7624' else 7.0
    for i in range(9): m.add(malezas + i * .08, clic(), .5, pan=rng.uniform(-.5, .5))
    if foco == '7624':
        for t in (4.5, 4.7, 4.9): m.add(t, pop(640), .3)
    m.add(6.4, barrido(1.1, 200, 2500), .6, pan=.3)              # al otro lote
    m.add(6.9, pop(560), .35); m.add(7.1, pop(680), .3)
    m.add(8.9, barrido(.45, 800, 8000), .55)                      # barrida ámbar
    m.add(9.0, barrido(.9, 200, 2000), .4)
    m.add(9.35, campana(), .5); m.add(9.6, blip(990), .22)

def mapa_historia(m):
    base(m, 3.0)
    m.add(.15, escaneo(1.9), .55)
    for t in (.35, .75): m.add(t, blip(1500), .25)
    m.add(1.1, pop(560), .35); m.add(1.9, pop(680), .35)
    for i in range(9): m.add(2.4 + i * .08, clic(), .5, pan=rng.uniform(-.5, .5))
    m.add(3.0, campana(), .5); m.add(3.3, blip(990), .22)

def chat(m):
    base(m, 0, con_bombo=False, suave=True)
    m.add(.05, pop(760), .45, pan=.3)                            # mensaje que sale
    for t in np.arange(.95, 2.0, .3): m.add(t, clic(), .12, pan=-.3)  # escribiendo…
    for t in (2.1, 3.2, 4.6, 6.0): m.add(t, pop(520), .45, pan=-.3)   # respuestas
    m.add(7.2, pop(760), .45, pan=.3)
    m.add(8.2, campana(), .45); m.add(8.5, blip(990), .22)

def recorrida(m):
    """Recorrida 00 (W50): escaneo del visor, hoja del informe, birome, tildes, sello, línea de tiempo."""
    base(m, 10.1, g_ritmo=.7)
    m.add(.2, escaneo(1.8), .5)
    m.add(.5, sello(), .55)                                      # cae el "00"
    m.add(2.95, barrido(.55, 900, 7000), .45, pan=-.2)            # entra la hoja
    for t, d in ((3.45, .35), (3.8, .3), (4.15, .5), (4.6, .3), (5.1, .3), (5.6, .4)): m.add(t, birome(d), .7, pan=.2)
    for t in (4.7, 5.2, 5.7): m.add(t, pop(880), .4)              # tildes
    m.add(6.7, sello(), 1.1)                                      # sello INCLUIDO
    m.add(7.95, barrido(1.0, 300, 3000), .35)                     # se llena la línea de tiempo
    for i in range(7): m.add(7.9 + i * .1, blip(880 * 2 ** (i / 12 * 2)), .18)
    m.add(8.6, pop(620), .35); m.add(9.0, pop(700), .3)
    m.add(10.1, barrido(.45, 800, 8000), .45)
    m.add(10.25, campana(), .5); m.add(10.6, blip(990), .22)

def viernes(m):
    base(m, 0, con_bombo=False, suave=True)
    for t in (.6, 1.3, 2.0): m.add(t, pop(600), .4)
    m.add(2.8, campana(), .4)

PIEZAS = {
    '2026-W50-recorrida-00': recorrida,
    '2026-W49-el-viernes': viernes,
    '2026-W48-sello-reel-ns7765': sellos_reel,
    '2026-W48-sello-reel-ns7624': sellos_reel,
    '2026-W48-sello-historia-tardio': sellos_historia,
    '2026-W48-reel-ns7765-tardio': lambda m: mapa_reel(m, '7765'),
    '2026-W48-reel-ns7624-tardio': lambda m: mapa_reel(m, '7624'),
    '2026-W48-historia-tardio-dos-lotes': mapa_historia,
    '2026-W48-historia-tardio-chat': chat,
}

def duracion(mp4):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp4],
                         capture_output=True, text=True, check=True).stdout
    return float(out.strip())

def escribir_wav(m, ruta):
    est = np.stack([m.L, m.R], 1); pico = np.abs(est).max() or 1
    est = est / pico * 10 ** (-1 / 20)
    with wave.open(ruta, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((est * 32767).astype('<i2').tobytes())

def main():
    filtro_n = [a for a in sys.argv[1:] if not a.startswith('-')]
    for nombre, fn in PIEZAS.items():
        if filtro_n and not any(f in nombre for f in filtro_n): continue
        if nombre.endswith('el-viernes'):
            candidatos = sorted(f[:-4] for f in os.listdir(VIDEO) if f.startswith(nombre) and f.endswith('.mp4'))
        else:
            candidatos = [nombre]
        for nombre in candidatos:
            procesar(nombre, fn)

def procesar(nombre, fn):
    mp4 = os.path.join(VIDEO, nombre + '.mp4')
    if not os.path.exists(mp4): print('  falta', mp4); return
    m = Mezcla(duracion(mp4)); fn(m)
    with tempfile.TemporaryDirectory() as tmp:
        wav = os.path.join(tmp, 'a.wav'); salida = os.path.join(tmp, 'v.mp4')
        escribir_wav(m, wav)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', mp4, '-i', wav,
                        '-map', '0:v:0', '-map', '1:a:0', '-c:v', 'copy',
                        '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '44100',
                        '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', salida], check=True)
        os.replace(salida, mp4)
    print(f'  {nombre}.mp4  con sonido ({m.dur:.1f} s)')

if __name__ == '__main__':
    main()
