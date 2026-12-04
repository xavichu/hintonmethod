"""Música original y efectos sincronizados (sintetizado: sin derechos de terceros).
Uso: python3 video_audio.py [slug ...]  -> escribe out/<slug>.wav y out/<prefijo>-<slug>-audio.mp4
"""
import os, sys, subprocess
import numpy as np
from scipy.signal import butter, lfilter
from scipy.io import wavfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import video_make as make  # noqa: E402

SR = 44100
BPM = 112
BEAT = 60 / BPM
rng = np.random.default_rng(7)

def note(m):  # MIDI -> Hz
    return 440.0 * 2 ** ((m - 69) / 12)

def env(n, a=0.005, d=0.25, s=0.0, r=0.05):
    t = np.arange(n) / SR
    e = np.where(t < a, t / a, np.exp(-(t - a) / d) * (1 - s) + s)
    tail = int(r * SR)
    if tail and n > tail:
        e[-tail:] *= np.linspace(1, 0, tail)
    return e

def lp(x, fc):
    b, a = butter(2, fc / (SR / 2))
    return lfilter(b, a, x)

def add(buf, x, t0, gain=1.0):
    i = int(t0 * SR)
    if i >= len(buf):
        return
    x = x[: len(buf) - i]
    buf[i:i + len(x)] += gain * x

# progresión I–V–vi–IV en Do mayor (cálida, positiva)
CHORDS = [(48, [60, 64, 67]), (43, [59, 62, 67]), (45, [60, 64, 69]), (41, [60, 65, 69])]

def music(total):
    n = int((total + 1) * SR)
    pad = np.zeros(n); pluck = np.zeros(n); bass = np.zeros(n); drums = np.zeros(n)
    bar = 4 * BEAT
    t = 0.0; k = 0
    while t < total + bar:
        root, tri = CHORDS[k % 4]
        # pad suave (dientes de sierra filtrados, ligeramente desafinados)
        m = int(bar * SR); tt = np.arange(m) / SR
        p = sum(((tt * note(x) * det) % 1.0 - 0.5) for x in tri for det in (0.997, 1.003))
        p = lp(p, 1200) * env(m, a=0.25, d=9, s=0.6, r=0.3)
        add(pad, p, t, 0.05)
        # bajo
        for b in range(4):
            mm = int(BEAT * 0.9 * SR); tb = np.arange(mm) / SR
            add(bass, np.sin(2 * np.pi * note(root - 12) * tb) * env(mm, 0.005, 0.35, 0.2), t + b * BEAT, 0.22)
        # arpegio pulsado en corcheas
        arp = tri + [tri[1] + 12, tri[2] + 12, tri[1] + 12, tri[0] + 12, tri[2]]
        for i in range(8):
            mm = int(BEAT / 2 * SR); ta = np.arange(mm) / SR
            f = note(arp[i % len(arp)] + 12)
            s = (np.sin(2 * np.pi * f * ta) + 0.3 * np.sin(4 * np.pi * f * ta)) * env(mm, 0.002, 0.12)
            add(pluck, s, t + i * BEAT / 2, 0.07)
        # batería: bombo en 1 y 3, palmada en 2 y 4, charles en corcheas
        for b in range(4):
            tb0 = t + b * BEAT
            if b in (0, 2):
                mm = int(0.25 * SR); tk = np.arange(mm) / SR
                f = 50 + 70 * np.exp(-tk * 30)
                add(drums, np.sin(2 * np.pi * np.cumsum(f) / SR) * env(mm, 0.001, 0.12), tb0, 0.45)
            else:
                mm = int(0.18 * SR)
                add(drums, lp(rng.standard_normal(mm), 3000) * env(mm, 0.001, 0.05), tb0, 0.12)
            for h in (0, 0.5):
                mm = int(0.05 * SR)
                hh = rng.standard_normal(mm); hh = hh - lp(hh, 7000)
                add(drums, hh * env(mm, 0.001, 0.015), tb0 + h * BEAT, 0.05)
        t += bar; k += 1
    mix = pad + pluck + bass + drums
    return mix[: int(total * SR)]

def pop(kind='in'):
    m = int(0.09 * SR); t = np.arange(m) / SR
    f = np.linspace(900, 1500, m) if kind == 'in' else np.linspace(1400, 700, m)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(m, 0.002, 0.03)

def whoosh():
    m = int(0.35 * SR)
    x = rng.standard_normal(m)
    x = lp(x, 2500) - lp(x, 300)
    return x * np.hanning(m)

def build(slug):
    v = make.VIDEOS[slug]
    scenes = list(v['scenes']) + [(5.0, make.end_card())]
    total = sum(d for d, _ in scenes)
    bgm = music(total)
    fx = np.zeros_like(bgm)
    acc = 0.0
    for i, (d, elems) in enumerate(scenes):
        if i:
            add(fx, whoosh(), acc - 0.15, 0.18)
        for _, t0, _ in elems:
            add(fx, pop(), acc + t0 + 0.05, 0.16)
        acc += d
    # fundido de entrada y salida
    fade = np.ones_like(bgm)
    fi, fo = int(0.6 * SR), int(1.5 * SR)
    fade[:fi] = np.linspace(0, 1, fi); fade[-fo:] = np.linspace(1, 0, fo)
    mix = bgm * fade + fx
    mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.85
    st = np.stack([mix, mix], axis=1)
    wav = os.path.join(make.OUT, f'{slug}.wav')
    wavfile.write(wav, SR, (st * 32767).astype(np.int16))
    vid = os.path.join(make.OUT, f"{make.BRAND['prefix']}-{slug}.mp4")
    tmp = os.path.join(make.OUT, f"{make.BRAND['prefix']}-{slug}-audio.tmp.mp4")
    r = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', vid, '-i', wav, '-map', '0:v', '-map', '1:a',
                        '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11',
                        '-shortest', '-movflags', '+faststart', tmp])
    if r.returncode == 0:
        os.replace(tmp, os.path.join(make.OUT, f"{make.BRAND['prefix']}-{slug}-audio.mp4"))

if __name__ == '__main__':
    for s in (sys.argv[1:] or make.VIDEOS):
        build(s)
