"""Original background music and small sound effects, synthesized with numpy so there is no licence to worry about."""
import numpy as np

SR = 24000


def _env(n, attack, release):
    e = np.ones(n, dtype="float32")
    a, r = min(int(attack * SR), n // 2), min(int(release * SR), n // 2)
    if a:
        e[:a] = np.linspace(0, 1, a, dtype="float32") ** 2
    if r:
        e[-r:] = np.minimum(e[-r:], np.linspace(1, 0, r, dtype="float32") ** 2)
    return e


def music(seconds):
    """A slow, quiet pad over four chords (Am, F, C, G). Peak level about 0.5."""
    n = int((seconds + 2) * SR)
    t = np.arange(n, dtype="float32") / SR
    chords = [(110.0, 220.0, 261.63, 329.63), (87.31, 174.61, 220.0, 261.63),
              (130.81, 196.0, 261.63, 329.63), (98.0, 196.0, 246.94, 293.66)]
    out = np.zeros(n, dtype="float32")
    seg = 6.0
    for k in range(int(seconds / seg) + 2):
        f = chords[k % 4]
        s0, s1 = int(k * seg * SR), min(n, int((k + 1) * seg * SR + 2 * SR))
        if s0 >= n:
            break
        tt = t[s0:s1]
        tone = np.zeros(len(tt), dtype="float32")
        for j, hz in enumerate(f):
            for detune in (0.997, 1.003):
                tone += np.sin(2 * np.pi * hz * detune * tt + j) * (0.5 if j == 0 else 0.3)
        tone *= 0.5 + 0.5 * np.sin(2 * np.pi * 0.12 * tt)  # slow breathing
        out[s0:s1] += tone * _env(len(tt), 2.0, 2.0)
    out /= max(1e-6, np.abs(out).max())
    out *= 0.5 * _env(n, 3.0, 3.0)
    return out[: int(seconds * SR)]


def _tick():
    t = np.arange(int(0.05 * SR)) / SR
    return (np.sin(2 * np.pi * 2200 * t) * np.exp(-t * 90)).astype("float32") * 0.5


def _pop():
    t = np.arange(int(0.09 * SR)) / SR
    f = 380 + 900 * t / 0.09
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 40)).astype("float32") * 0.5


def _ding():
    t = np.arange(int(0.6 * SR)) / SR
    return ((np.sin(2 * np.pi * 880 * t) + 0.5 * np.sin(2 * np.pi * 1320 * t)) * np.exp(-t * 7)).astype("float32") * 0.4


def _whoosh():
    rng = np.random.default_rng(3)
    n = int(0.35 * SR)
    noise = rng.standard_normal(n).astype("float32")
    k = 60
    smooth = np.convolve(noise, np.ones(k) / k, mode="same")
    env = np.sin(np.linspace(0, np.pi, n)) ** 2
    return (smooth * env * 3.0).astype("float32") * 0.35


SOUNDS = {"tick": _tick, "pop": _pop, "ding": _ding, "whoosh": _whoosh}


def sfx_track(events, seconds):
    """events: list of (time_seconds, name). Returns a mono track of the given length."""
    track = np.zeros(int(seconds * SR) + SR, dtype="float32")
    cache = {}
    for at, name in events:
        if name not in cache:
            cache[name] = SOUNDS[name]()
        clip, i = cache[name], int(at * SR)
        if i < 0 or i >= len(track):
            continue
        end = min(len(track), i + len(clip))
        track[i:end] += clip[: end - i]
    return track[: int(seconds * SR)]
