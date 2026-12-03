#!/usr/bin/env python3
"""cama.py: cama musical original de suspense/espionagem para ficar sob a narração.

Lá menor, 92 bpm, progressão Am–F–Dm–E, sem melodia de tema nenhum:
  baixo em colcheias, pad grave levemente desafinado, vibrafone esparso (parciais 1, 3 e 5)
  e chimbal de ruído. Quatro variações tocadas na ordem 0,1,2,1,0,3,2,1; só a variação 2
  leva o vibrafone uma oitava abaixo. Depois: passa-baixas de 3200 Hz, uma sala curta
  (resposta de ruído de 1,4 s), fade-in de 1 s e fade-out de 3 s.

A saída fica com nível ativo de -20 dBFS RMS. Na mixagem, ponha a cama 24 dB abaixo do nível
ativo da voz quando há fala, 17 dB abaixo nos respiros, e zere dentro dos trechos de filme.
Com --voz, o script já faz esse ducking a partir da própria voz.

  python3 cama.py --dur 300 --out cama.wav
  python3 cama.py --voz narracao.wav --out cama_mix.wav      # cama já abaixada sob a voz
Requer numpy e scipy."""
import argparse
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.ndimage import uniform_filter1d

SR = 48000


def suave(x, k):
    return uniform_filter1d(uniform_filter1d(x, k, mode='constant'), k, mode='constant')


def ativo(x, k=int(.4 * SR), gate=-50):
    """Nível ativo em RMS linear: média dos blocos de 400 ms acima do gate."""
    q = x[:len(x) // k * k].reshape(-1, k)
    r = np.sqrt((q ** 2).mean(1))
    r = r[r > 10 ** (gate / 20)]
    return float(np.sqrt(np.mean(r ** 2))) if len(r) else 1e-4


def hz(m):
    return 440 * 2 ** ((m - 69) / 12)


def nota(f, d, at=.01, dec=3., harm=(1, .3, .1)):
    t = np.arange(int(d * SR)) / SR
    y = sum(h * np.sin(2 * np.pi * f * (i + 1) * t) for i, h in enumerate(harm))
    return (y * np.minimum(t / at, 1) * np.exp(-dec * t)).astype(np.float32)


BPM = 92
BEAT = 60 / BPM
BAR = BEAT * 4
PROG = [(45, [57, 60, 64]), (41, [57, 60, 65]), (38, [57, 62, 65]), (40, [56, 59, 64])]  # Am F Dm E
MOTIVOS = [[(0, 76), (1.5, 72), (2.5, 69)], [(0.5, 72), (2, 77), (3, 76)],
           [(0, 74), (1, 69), (2.5, 65)], [(0.5, 71), (1.5, 68), (3, 64)]]
ORDEM = [0, 1, 2, 1, 0, 3, 2, 1]


def laco(var, rng):
    n = int(BAR * 4 * SR)
    y = np.zeros(n + SR * 4, np.float32)
    for bi, (baixo, acorde) in enumerate(PROG):
        t0 = bi * BAR
        for q in range(8):                                   # baixo em colcheias (var 2 só nos tempos)
            if var % 3 == 2 and q % 2:
                continue
            i = int((t0 + q * BEAT / 2) * SR)
            x = nota(hz(baixo), .45, .008, 7, (1, .5, .15)) * (.5 if q % 2 else .8)
            y[i:i + len(x)] += x
        t = np.arange(int(BAR * SR)) / SR                    # pad grave desafinado
        for m in acorde:
            pad = (np.sin(2 * np.pi * hz(m - 12) * t) + .5 * np.sin(2 * np.pi * hz(m - 12) * 1.003 * t))
            pad *= np.sin(np.pi * t / BAR) ** .7 * .09
            i = int(t0 * SR)
            y[i:i + len(pad)] += pad.astype(np.float32)
        if var % 2 == 0:                                     # vibrafone esparso (var 2 uma oitava abaixo)
            for bt, m in MOTIVOS[bi]:
                i = int((t0 + bt * BEAT) * SR)
                x = nota(hz(m + (0 if var % 4 == 0 else -12)), 1.6, .004, 2.6, (1, .0, .25, 0, .06)) * .22
                y[i:i + len(x)] += x
        for q in range(4):                                   # chimbal de ruído no contratempo
            i = int((t0 + (q + .5) * BEAT) * SR)
            k = int(.05 * SR)
            h = rng.standard_normal(k).astype(np.float32) * np.exp(-np.arange(k) / (.012 * SR)) * .035
            y[i:i + len(h)] += h
    y[:SR * 4] += y[n:]                                      # cauda volta para o começo: laço sem emenda
    return y[:n]


def cama(dur, seed=7):
    rng = np.random.default_rng(seed)
    nt = int(dur * SR)
    lacos = [laco(v, rng) for v in range(4)]
    y = np.zeros(nt, np.float32)
    i = v = 0
    while i < nt:
        x = lacos[ORDEM[v % 8]]
        n = min(len(x), nt - i)
        y[i:i + n] = x[:n]
        i += n
        v += 1
    y = sosfilt(butter(2, 3200, 'low', fs=SR, output='sos'), y).astype(np.float32)
    t = np.arange(int(1.4 * SR)) / SR
    ir = (rng.standard_normal(len(t)) * np.exp(-t / .35)).astype(np.float32)
    ir /= np.sqrt((ir ** 2).sum())
    y = (.8 * y + .45 * fftconvolve(y, ir)[:len(y)]).astype(np.float32)
    y *= 10 ** (-20 / 20) / ativo(y)
    fi, fo = int(1.0 * SR), min(int(3.0 * SR), nt)
    y[:fi] *= np.linspace(0, 1, fi)
    y[nt - fo:] *= np.linspace(1, 0, fo)
    return y


def abaixa_sob_voz(c, voz, sob_voz=-24., no_respiro=-17.):
    """Ganho da cama segue a voz: sob_voz dB abaixo do nível ativo dela quando há fala, no_respiro nos silêncios."""
    vref = ativo(voz)
    env = np.sqrt(suave(voz ** 2, int(.03 * SR)) + 1e-12)
    fala = (env > vref * 10 ** (-20 / 20)).astype(np.float32)
    fala = np.clip(suave(fala, int(.45 * SR)) * 1.6, 0, 1)   # pausas curtas contam como fala
    livre = 1 - fala
    gv, gr = 10 ** (sob_voz / 20), 10 ** (no_respiro / 20)
    c = c / ativo(c) * vref
    return (c * (gv + (gr - gv) * livre)).astype(np.float32)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--dur', type=float, help='duração em segundos (sem --voz)')
    ap.add_argument('--voz', help='WAV mono ou estéreo da narração; a cama sai com a duração dela e já abaixada')
    ap.add_argument('--out', default='cama.wav')
    ap.add_argument('--seed', type=int, default=7)
    a = ap.parse_args()
    if a.voz:
        sr, v = wavfile.read(a.voz)
        if sr != SR:
            raise SystemExit(f'a voz precisa estar em {SR} Hz (está em {sr}); converta com ffmpeg -ar {SR}')
        v = v.astype(np.float32)
        if v.ndim > 1:
            v = v.mean(1)
        if np.abs(v).max() > 1.5:
            v /= 32768
        y = abaixa_sob_voz(cama(len(v) / SR, a.seed), v)
    elif a.dur:
        y = cama(a.dur, a.seed)
    else:
        raise SystemExit('passe --dur ou --voz')
    wavfile.write(a.out, SR, (np.clip(y, -1, 1) * 32767).astype(np.int16))
    print(f'{a.out}: {len(y) / SR:.1f} s, pico {20 * np.log10(np.abs(y).max() + 1e-9):.1f} dBFS')


if __name__ == '__main__':
    main()
