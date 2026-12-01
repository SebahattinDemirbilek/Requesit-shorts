"""Generate an original, royalty-free background track for a Short.

Usage: python3 music.py <out.wav> <seconds> [seed]
Same seed -> same track. Different seeds vary key, tempo, progression and arp pattern.
"""
import sys, numpy as np, wave

SR = 44100
out, dur = sys.argv[1], float(sys.argv[2])
rng = np.random.default_rng(int(sys.argv[3]) if len(sys.argv) > 3 else None)

bpm = rng.choice([100, 105, 110, 115])
beat = 60 / bpm
root = rng.choice([57, 58, 60, 62, 55])  # A, Bb, C, D, G (midi)
progs = [[0, 5, 3, 4], [0, 4, 5, 3], [5, 3, 0, 4], [0, 3, 4, 4]]  # scale degrees
prog = progs[rng.integers(len(progs))]
major = [0, 2, 4, 5, 7, 9, 11]
n = int(SR * dur)
t = np.arange(n) / SR
mix = np.zeros(n)

def hz(m): return 440 * 2 ** ((m - 69) / 12)

def tone(f, length, harm=(1, .5, .25), decay=3.0, attack=.01):
    tt = np.arange(int(SR * length)) / SR
    w = sum(a * np.sin(2 * np.pi * f * (i + 1) * tt) for i, a in enumerate(harm))
    env = np.minimum(1, tt / attack) * np.exp(-decay * tt)
    return w * env

def add(sig, start, gain):
    i = int(start * SR)
    if i >= n: return
    seg = sig[: n - i]
    mix[i:i + len(seg)] += seg * gain

def chord_notes(deg):
    return [root + major[(deg + k) % 7] + 12 * ((deg + k) // 7) for k in (0, 2, 4)]

bar = 4 * beat
arp = rng.choice([[0, 1, 2, 1], [0, 2, 1, 2], [2, 1, 0, 1]], axis=0)
nbars = int(np.ceil(dur / bar))
for b in range(nbars):
    notes = chord_notes(prog[b % 4])
    s = b * bar
    for m in notes:  # soft pad
        add(tone(hz(m), bar, (1, .3, .1), decay=.6, attack=.25), s, .07)
    add(tone(hz(notes[0] - 24), bar, (1, .4), decay=1.2, attack=.02), s, .22)  # bass
    for k in range(8):  # pluck arp, 8th notes
        m = notes[arp[k % 4]] + 12
        add(tone(hz(m), beat, (1, .4, .2, .1), decay=7), s + k * beat / 2, .06)
    for k in range(4):  # kick
        kt = np.arange(int(SR * .35)) / SR
        kick = np.sin(2 * np.pi * (50 + 90 * np.exp(-30 * kt)) * kt) * np.exp(-9 * kt)
        add(kick, s + k * beat, .55)
    for k in range(8):  # hats on off-beats
        if k % 2:
            hat = rng.standard_normal(int(SR * .05)) * np.exp(-90 * np.arange(int(SR * .05)) / SR)
            add(np.diff(hat, prepend=0), s + k * beat / 2, .05)
    for k in (1, 3):  # soft clap
        cl = rng.standard_normal(int(SR * .12)) * np.exp(-30 * np.arange(int(SR * .12)) / SR)
        add(cl, s + k * beat, .06)

fade = np.ones(n)
fi, fo = int(SR * .4), int(SR * 1.2)
fade[:fi] = np.linspace(0, 1, fi)
fade[-fo:] = np.linspace(1, 0, fo)
mix *= fade
mix = np.tanh(mix * 1.4) / np.tanh(1.4)
mix /= max(1e-9, np.abs(mix).max()) / 0.8
st = np.stack([mix, mix], 1)
with wave.open(out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((st * 32767).astype(np.int16).tobytes())
print(f"{out}: {bpm} bpm, root {root}, prog {prog}")
