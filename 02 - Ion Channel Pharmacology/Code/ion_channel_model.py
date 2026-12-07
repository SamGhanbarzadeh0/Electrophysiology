"""Hodgkin-Huxley membrane with tonic and activity-dependent channel block."""

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from numba import njit

CM, GNA, GK, GL = 1.0, 120.0, 36.0, 0.3
ENA, EK, EL = 50.0, -77.0, -54.4
DT, PRE, DUR, POST, AMP = 0.02, 100.0, 100.0, 50.0, 10.0
TAU = 200.0
DOSES = np.logspace(-2, 2, 33)
DRUGS = {"TTX": (5.0, "nM"), "TEA": (0.4, "mM"),
         "Lidocaine": (100.0, "µM"), "4-AP": (1.0, "mM")}
NAMES = ["TTX", "TEA", "Lidocaine", "4-AP", "TTX + TEA", "Lidocaine + 4-AP"]

x10 = 1 / np.expm1(1000 / (10 * TAU))
x50 = 1 / np.expm1(1000 / (50 * TAU))
KUSE = 3 * x10 * x50 / (x50 - 4 * x10)
AUSE = 1 + KUSE / x10


@njit
def vtrap(x):
    if abs(x) < 1e-7:
        return 10 + x / 2 + x * x / 120
    return x / (-np.expm1(-x / 10))


@njit
def gates(v):
    return (0.1 * vtrap(v + 40), 4 * np.exp(-(v + 65) / 18),
            0.07 * np.exp(-(v + 65) / 20), 1 / (1 + np.exp(-(v + 35) / 10)),
            0.01 * vtrap(v + 55), 0.125 * np.exp(-(v + 65) / 80))


@njit
def steady(v):
    a, b, c, d, e, f = gates(v)
    return a / (a + b), c / (c + d), e / (e + f)


def rest_current(v):
    m, h, n = steady(v)
    return GNA * m**3 * h * (v - ENA) + GK * n**4 * (v - EK) + GL * (v - EL)
VREST = brentq(rest_current, -70, -60)
REST = np.array([VREST, *steady(VREST), 0.0])


@njit
def hill(d):
    return d / (1 + d)


@njit
def factor(x):
    return 1 + AUSE * x / (KUSE + x)


@njit
def block(b, use, x):
    return min(1.0, b * (factor(x) if use else 1.0))


@njit
def rhs(v, m, h, n, x, I, bna, bk, use):
    a, b, c, d, e, f = gates(v)
    bn = block(bna, use, x)
    return ((I - GNA * (1 - bn) * m * m * m * h * (v - ENA)
             - GK * (1 - bk) * n**4 * (v - EK) - GL * (v - EL)) / CM,
            a * (1 - m) - b * m, c * (1 - h) - d * h, e * (1 - n) - f * n)


@njit
def advance(y, I, bna, bk, use, dt):
    v, m, h, n, x = y
    xm = x * np.exp(-dt / (2 * TAU))
    xe = xm * np.exp(-dt / (2 * TAU))
    a = rhs(v, m, h, n, x, I, bna, bk, use)
    b = rhs(v + dt * a[0] / 2, m + dt * a[1] / 2, h + dt * a[2] / 2, n + dt * a[3] / 2, xm,
        I, bna, bk, use)
    c = rhs(v + dt * b[0] / 2, m + dt * b[1] / 2, h + dt * b[2] / 2, n + dt * b[3] / 2, xm,
        I, bna, bk, use)
    d = rhs(v + dt * c[0], m + dt * c[1], h + dt * c[2], n + dt * c[3], xe, I, bna, bk, use)
    out = np.empty(5)
    for j in range(4):
        out[j] = y[j] + dt * (a[j] + 2 * b[j] + 2 * c[j] + d[j]) / 6
    if use and v < 0 <= out[0]:
        xe += np.exp(-dt * (1 + v / (out[0] - v)) / TAU)
    out[4] = xe
    return out


@njit
def run(y0, drive, bna, bk, use, dt):
    out = np.empty((len(drive) + 1, 5))
    out[0] = y0
    for j in range(len(drive)):
        out[j + 1] = advance(out[j], drive[j], bna, bk, use, dt)
    return out


@njit
def fires(y0, steps, I, bna, bk, use, dt, regenerative=False):
    y = y0.copy()
    for j in range(steps):
        old = y
        v = old[0]
        y = advance(old, I, bna, bk, use, dt)
        if v < 0 <= y[0]:
            if not regenerative:
                return True
            # Interpolate the gates at the crossing; use the pre-event block.
            z = -v / (y[0] - v)
            m = old[1] + z * (y[1] - old[1])
            h = old[2] + z * (y[2] - old[2])
            x = old[4] * np.exp(-z * dt / TAU)
            ina = GNA * (1 - block(bna, use, x)) * m**3 * h * ENA
            if ina > I:
                return True
    return False


def params(name, d):
    b = float(hill(d))
    return (b if name in ("TTX", "Lidocaine", "TTX + TEA", "Lidocaine + 4-AP") else 0.0,
        b if name in ("TEA", "4-AP", "TTX + TEA", "Lidocaine + 4-AP") else 0.0,
        name in ("Lidocaine", "Lidocaine + 4-AP"))


def crossing(t, v):
    j = np.flatnonzero((v[:-1] < 0) & (v[1:] >= 0))
    return t[j] - v[j] * (t[j + 1] - t[j]) / (v[j + 1] - v[j])


def exposure(p, dt=DT):
    return run(REST, np.zeros(round(PRE / dt)), *p, dt)


def step(p, I=AMP, dt=DT):
    a = exposure(p, dt)
    b = run(a[-1], np.r_[np.full(round(DUR / dt), I), np.zeros(round(POST / dt))], *p, dt)
    y = np.vstack((a[:-1], b))
    return np.arange(len(y)) * dt - PRE, y

def morphology(t, v, s):
    if not len(s):
        return np.nan, np.nan, np.nan
    j = int(np.searchsorted(t, s[0]))
    lo = np.searchsorted(t, 0)
    end = np.searchsorted(t, s[1]) if len(s) > 1 else len(t)
    kset = (np.flatnonzero((v[j:end - 1] >= v[j - 1:end - 2])
                           & (v[j:end - 1] > v[j + 1:end])) + j
            if end > j + 1 else np.array([], int))
    if not len(kset):
        return np.nan, np.nan, np.nan
    k = kset[0]
    q = lo + int(np.argmin(v[lo:k + 1]))
    amp = v[k] - v[q]
    half = v[q] + amp / 2
    l = np.flatnonzero((v[q:k] < half) & (v[q + 1:k + 1] >= half)) + q
    r = np.flatnonzero((v[k:end - 1] >= half) & (v[k + 1:end] < half)) + k
    if not len(l) or not len(r):
        return amp, np.nan, v[k]
    def interp(i):
        return t[i] + (half - v[i]) * (t[i + 1] - t[i]) / (v[i + 1] - v[i])
    return amp, interp(r[0]) - interp(l[-1]), v[k]


def metrics(t, y):
    v = y[:, 0]
    s = crossing(t, v)
    a = s[(s >= 0) & (s < DUR)]
    amp, w, pk = morphology(t, v, a)
    return {"spikes": len(a), "rate_Hz": len(a) * 1000 / DUR,
        "latency_ms": a[0] if len(a) else np.nan, "amplitude_mV": amp, "width_ms": w,
        "peak_mV": pk, "pre_spikes": int(np.sum(s < 0)),
        "pre_voltage_mV": v[np.searchsorted(t, 0)],
        "end_voltage_mV": v[np.searchsorted(t, DUR)]}


def threshold(p, dt=DT, regenerative=True):
    y = exposure(p, dt)[-1]
    steps = round(DUR / dt)
    if fires(y, steps, 0.0, *p, dt, regenerative):
        return 0.0
    for I in np.arange(2.5, 100.01, 2.5):
        if fires(y, steps, I, *p, dt, regenerative):
            lo, hi = I - 2.5, I
            for _ in range(11):
                mid = (lo + hi) / 2
                if fires(y, steps, mid, *p, dt, regenerative):
                    hi = mid
                else:
                    lo = mid
            return hi
    return np.nan

def ref_rhs(t, y, I, p):
    v, m, h, n, x = y
    def vt(z):
        return 10 + z / 2 + z * z / 120 if abs(z) < 1e-7 else z / (-np.expm1(-z / 10))
    am = 0.1 * vt(v + 40)
    bm = 4 * np.exp(-(v + 65) / 18)
    ah = 0.07 * np.exp(-(v + 65) / 20)
    bh = 1 / (1 + np.exp(-(v + 35) / 10))
    an = 0.01 * vt(v + 55)
    bn = 0.125 * np.exp(-(v + 65) / 80)
    bna = min(1.0, p[0] * (1 + AUSE * x / (KUSE + x) if p[2] else 1.0))
    bk = p[1]
    return np.array([I - 120 * (1 - bna) * m**3 * h * (v - 50)
                     - 36 * (1 - bk) * n**4 * (v + 77) - 0.3 * (v + 54.4),
                     am * (1 - m) - bm * m, ah * (1 - h) - bh * h,
                     an * (1 - n) - bn * n, -x / TAU])


def reference(p):
    y = REST.copy()
    pieces = []
    for l, r, I in [(-PRE, 0.0, 0.0), (0.0, DUR, AMP), (DUR, DUR + POST, 0.0)]:
        a = l
        while a < r - 1e-10:
            def ev(t, y):
                return y[0]
            ev.direction = 1
            ev.terminal = True
            sol = solve_ivp(lambda t, y: ref_rhs(t, y, I, p), (a, r), y, method="DOP853",
                rtol=2e-10, atol=2e-11, max_step=0.25, dense_output=True,
                events=ev if p[2] else None)
            if not sol.success:
                raise RuntimeError(sol.message)
            b = sol.t[-1]
            pieces.append((a, b, sol.sol))
            y = sol.y[:, -1].copy()
            a = b
            if p[2] and len(sol.t_events[0]):
                y[4] += 1
                eps = min(1e-7, r - a)
                y += eps * ref_rhs(a, y, I, p)
                a += eps
            else:
                break
    def sample(t):
        out = np.full((len(t), 5), np.nan)
        for l, r, sol in pieces:
            keep = (t >= l - 1e-7) & (t <= r + 1e-10)
            out[keep] = sol(t[keep]).T
        return out
    return sample
