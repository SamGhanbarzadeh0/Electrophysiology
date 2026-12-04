"""Membrane and cable solvers used in Project 01."""

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from numba import njit


DT = 0.001


@njit
def temperature_factor(T):
    return 3 ** ((T - 6.3) / 10)


@njit
def vt(x, k):
    z = x / k
    if abs(z) < 1e-6:
        return k * (1 + z / 2 + z * z / 12)
    return x / -np.expm1(-z)


@njit
def rates(v):
    return (
        0.1 * vt(v + 40, 10),
        4 * np.exp(-(v + 65) / 18),
        0.07 * np.exp(-(v + 65) / 20),
        1 / (1 + np.exp(-(v + 35) / 10)),
        0.01 * vt(v + 55, 10),
        0.125 * np.exp(-(v + 65) / 80),
    )


@njit
def ss(v):
    r = rates(v)
    return np.array([r[0] / (r[0] + r[1]), r[2] / (r[2] + r[3]), r[4] / (r[4] + r[5])])


@njit
def ion(v, m, h, n, gn=120.0, gk=36.0, gl=0.3, el=-54.4):
    return gn * m ** 3 * h * (v - 50) + gk * n ** 4 * (v + 77) + gl * (v - el)


V0 = brentq(lambda v: ion(v, *ss(v)), -80, -50)
Y0 = np.r_[V0, ss(V0)]


@njit
def rhs(y, I, q):
    v, m, h, n = y
    r = rates(v)
    return np.array(
        [
            I - ion(v, m, h, n),
            q * (r[0] * (1 - m) - r[1] * m),
            q * (r[2] * (1 - h) - r[3] * h),
            q * (r[4] * (1 - n) - r[5] * n),
        ],
    )


@njit(inline="always")
def rhs_scalar(v, m, h, n, I, q):
    am, bm, ah, bh, an, bn = rates(v)
    return (
        I - ion(v, m, h, n),
        q * (am * (1 - m) - bm * m),
        q * (ah * (1 - h) - bh * h),
        q * (an * (1 - n) - bn * n),
    )


@njit
def run(T, dt, dur, I, width, second=0.0, gap=0.0, width2=0.0):
    q = temperature_factor(T)
    N = int(round(dur / dt))
    out = np.empty((N + 1, 4))
    out[0] = Y0
    v, m, h, n = Y0
    for j in range(N):
        t = (j + 0.5) * dt
        a = I if t < width else 0.0
        if width + gap <= t < width + gap + width2:
            a += second
        a1, b1, c1, d1 = rhs_scalar(v, m, h, n, a, q)
        a2, b2, c2, d2 = rhs_scalar(
            v + dt / 2 * a1,
            m + dt / 2 * b1,
            h + dt / 2 * c1,
            n + dt / 2 * d1,
            a,
            q,
        )
        a3, b3, c3, d3 = rhs_scalar(
            v + dt / 2 * a2,
            m + dt / 2 * b2,
            h + dt / 2 * c2,
            n + dt / 2 * d2,
            a,
            q,
        )
        a4, b4, c4, d4 = rhs_scalar(
            v + dt * a3,
            m + dt * b3,
            h + dt * c3,
            n + dt * d3,
            a,
            q,
        )
        v += dt * (a1 + 2 * a2 + 2 * a3 + a4) / 6
        m += dt * (b1 + 2 * b2 + 2 * b3 + b4) / 6
        h += dt * (c1 + 2 * c2 + 2 * c3 + c4) / 6
        n += dt * (d1 + 2 * d2 + 2 * d3 + d4) / 6
        out[j + 1, 0] = v
        out[j + 1, 1] = m
        out[j + 1, 2] = h
        out[j + 1, 3] = n
    return out


def current_at(t, amp, width, amp2=0.0, gap=0.0, width2=0.0):
    return (
        amp * ((t >= 0) & (t < width))
        + amp2 * ((t >= width + gap) & (t < width + gap + width2))
    )


def events(y, dt, amp, width, amp2=0.0, gap=0.0, width2=0.0, level=-20.0):
    v = y[:, 0]
    ix = np.flatnonzero((v[:-1] < level) & (v[1:] >= level))
    frac = (level - v[ix]) / (v[ix + 1] - v[ix])
    ts = (ix + frac) * dt
    gates = y[ix, 1:] + frac[:, None] * (y[ix + 1, 1:] - y[ix, 1:])
    ina = 120 * gates[:, 0] ** 3 * gates[:, 1] * (50 - level)
    good = ina > current_at(ts, amp, width, amp2, gap, width2)
    return ts[good], ix[good]


def measure(y, dt, amp, width):
    v = y[:, 0]
    ev, ix = events(y, dt, amp, width)
    zero = np.count_nonzero((v[:-1] < 0) & (v[1:] >= 0))
    peak = fwhm = np.nan
    if len(ix):
        end = ix[1] if len(ix) > 1 else len(v)
        k = ix[0] + np.argmax(v[ix[0]:end])
        peak = v[k]
        half = V0 + (peak - V0) / 2
        up = np.flatnonzero((v[:k] < half) & (v[1:k + 1] >= half))
        down = np.flatnonzero((v[k:-1] >= half) & (v[k + 1:] < half)) + k
        if len(up) and len(down):
            a = up[-1]
            b = down[0]
            fwhm = dt * (
                b + (half - v[b]) / (v[b + 1] - v[b])
                - (a + (half - v[a]) / (v[a + 1] - v[a]))
            )
    return {
        "count": len(ev),
        "zero_crossings": zero,
        "peak_mV": peak,
        "amplitude_mV": peak - V0,
        "fwhm_ms": fwhm,
        "first_ms": ev[0] if len(ev) else np.nan,
        "max_voltage_mV": v.max(),
    }


@njit
def cable(T, dt, dx, L, amp, width, D, lesion=False, load=1.0, leak=1.0):
    # Strang splitting with exponential-midpoint reaction integration.
    N = int(round(L / dx))
    nt = int(round(15 / dt))
    q = temperature_factor(T)
    v = np.full(N, V0)
    gates = np.empty((N, 3))
    for i in range(N):
        gates[i] = Y0[1:]
    C = np.ones(N)
    gl = np.full(N, 0.3)
    gn = np.full(N, 120.0)
    el = np.full(N, -54.4)
    for i in range(N):
        if lesion and 1.5 <= (i + 0.5) * dx < 1.8:
            C[i] = load
            gl[i] = 0.3 * leak
            el[i] = V0 + (
                gn[i] * gates[i, 0] ** 3 * gates[i, 1] * (V0 - 50)
                + 36 * gates[i, 2] ** 4 * (V0 + 77)
            ) / gl[i]
    arrivals = np.full(N, np.nan)
    peaks = v.copy()
    tmp = v.copy()
    mid = v.copy()
    stride = max(1, int(round(0.02 / dt)))
    hist = np.empty((nt // stride + 1, N))
    hist[0] = v
    for k in range(nt):
        t = (k + 0.5) * dt
        for i in range(N):
            left = v[max(i - 1, 0)]
            right = v[min(i + 1, N - 1)]
            mid[i] = v[i] + 0.25 * dt * D * (left - 2 * v[i] + right) / (dx * dx * C[i])
        for i in range(N):
            tmp[i] = v[i] + (
                0.5 * dt * D
                * (mid[max(0, i - 1)] - 2 * mid[i] + mid[min(N - 1, i + 1)])
            ) / (dx * dx * C[i])
        # Predict midpoint voltage, then update the gates and voltage.
        for i in range(N):
            vv = tmp[i]
            m, h, n = gates[i]
            a = amp if t < width and (i + 0.5) * dx < 0.2 else 0.0
            g1 = gn[i] * m ** 3 * h
            g2 = 36 * n ** 4
            g = g1 + g2 + gl[i]
            eq = (a + g1 * 50 - g2 * 77 + gl[i] * el[i]) / g
            vm = eq + (vv - eq) * np.exp(-0.5 * dt * g / C[i])
            rr = rates(vm)
            mh = rr[0] / (rr[0] + rr[1])
            hh = rr[2] / (rr[2] + rr[3])
            nh = rr[4] / (rr[4] + rr[5])
            mm = mh + (m - mh) * np.exp(-0.5 * dt * q * (rr[0] + rr[1]))
            hm = hh + (h - hh) * np.exp(-0.5 * dt * q * (rr[2] + rr[3]))
            nm = nh + (n - nh) * np.exp(-0.5 * dt * q * (rr[4] + rr[5]))
            g1 = gn[i] * mm ** 3 * hm
            g2 = 36 * nm ** 4
            g = g1 + g2 + gl[i]
            eq = (a + g1 * 50 - g2 * 77 + gl[i] * el[i]) / g
            tmp[i] = eq + (vv - eq) * np.exp(-dt * g / C[i])
            gates[i, 0] = mh + (m - mh) * np.exp(-dt * q * (rr[0] + rr[1]))
            gates[i, 1] = hh + (h - hh) * np.exp(-dt * q * (rr[2] + rr[3]))
            gates[i, 2] = nh + (n - nh) * np.exp(-dt * q * (rr[4] + rr[5]))
        for i in range(N):
            mid[i] = tmp[i] + (
                0.25 * dt * D
                * (tmp[max(0, i - 1)] - 2 * tmp[i] + tmp[min(N - 1, i + 1)])
            ) / (dx * dx * C[i])
        for i in range(N):
            new = tmp[i] + (
                0.5 * dt * D
                * (mid[max(0, i - 1)] - 2 * mid[i] + mid[min(N - 1, i + 1)])
            ) / (dx * dx * C[i])
            old = v[i]
            if np.isnan(arrivals[i]) and old < -20 <= new:
                arrivals[i] = (k + (-20 - old) / (new - old)) * dt
            peaks[i] = max(peaks[i], new)
            v[i] = new
        if (k + 1) % stride == 0:
            hist[(k + 1) // stride] = v
    return arrivals, peaks, hist


D = 0.03
L = 4.0
DX = 0.025
CDT = 0.005
AMP = 200.0
WIDTH = 0.5


def cable_case(T, dx=DX, dt=CDT, load=1.0, leak=1.0, lesion=False):
    arr, peak, hist = cable(T, dt, dx, L, AMP, WIDTH, D, lesion, load, leak)
    x = (np.arange(len(arr)) + 0.5) * dx
    idx = (x >= 2.2) & (x <= 3) if lesion else (x >= 1) & (x <= 3)
    passed = np.isfinite(arr[idx]).all()
    vel = r2 = np.nan
    if passed:
        k, b = np.polyfit(x[idx], arr[idx], 1)
        pred = k * x[idx] + b
        r2 = 1 - (
            np.sum((arr[idx] - pred) ** 2)
            / np.sum((arr[idx] - arr[idx].mean()) ** 2)
        )
        vel = 10 / k if k > 0 else np.nan
    meta = {
        "temperature_C": T,
        "dx_cm": dx,
        "dt_ms": dt,
        "load": load,
        "leak_factor": leak,
        "lesion": lesion,
        "propagated": passed,
        "velocity_m_s": vel,
        "arrival_r2": r2,
        "proximal_peak_mV": peak[np.argmin(abs(x - 0.1))],
        "distal_peak_mV": peak[np.argmin(abs(x - 3))],
        "distal_arrival_ms": arr[np.argmin(abs(x - 3))],
    }
    return meta, x, arr, peak, hist


def ref_membrane(T, I, width, duration, dt):
    q = 3 ** ((T - 6.3) / 10)
    tt = np.arange(round(duration / dt) + 1) * dt
    yy = np.empty((len(tt), 4))
    y = Y0.copy()
    bounds = sorted(set([0.0, min(width, duration), duration]))
    for a, b in zip(bounds[:-1], bounds[1:]):
        cur = I if a < width else 0.0
        idx = (tt >= a - 1e-10) & (tt <= b + 1e-10)
        t_eval = np.clip(tt[idx], a, b)
        sol = solve_ivp(
            lambda t, z: rhs(z, cur, q),
            (a, b),
            y,
            method="DOP853",
            rtol=1e-10,
            atol=1e-12,
            dense_output=True,
        )
        assert sol.success
        yy[idx] = sol.sol(t_eval).T
        y = sol.y[:, -1]
    return yy


def mol_reference(T, dx=DX, dt=0.005, lesion=False, load=1.0, leak=1.0):
    x = (np.arange(round(L / dx)) + 0.5) * dx
    N = len(x)
    C = np.ones(N)
    gl = np.full(N, 0.3)
    el = np.full(N, -54.4)
    mask = (x >= 1.5) & (x < 1.8) & lesion
    C[mask] = load
    gl[mask] *= leak
    el[mask] = V0 + (
        120 * Y0[1] ** 3 * Y0[2] * (V0 - 50)
        + 36 * Y0[3] ** 4 * (V0 + 77)
    ) / gl[mask]
    initial = np.broadcast_to(Y0[:, None], (4, N)).copy().ravel()
    q = 3 ** ((T - 6.3) / 10)

    def fun(t, y, stim):
        v, m, h, n = y.reshape(4, N)
        z1 = v + 40
        z2 = v + 55

        def vr(z):
            u = z / 10
            res = np.empty_like(z)
            small = abs(u) < 1e-6
            res[small] = 10 * (1 + u[small] / 2 + u[small] ** 2 / 12)
            res[~small] = z[~small] / -np.expm1(-u[~small])
            return res

        am = 0.1 * vr(z1)
        bm = 4 * np.exp(-(v + 65) / 18)
        ah = 0.07 * np.exp(-(v + 65) / 20)
        bh = 1 / (1 + np.exp(-(v + 35) / 10))
        an = 0.01 * vr(z2)
        bn = 0.125 * np.exp(-(v + 65) / 80)
        dv = np.diff(np.r_[v[0], v, v[-1]], n=2) * D / dx ** 2
        cur = stim * (x < 0.2)
        return np.r_[
            (
                cur + dv - 120 * m ** 3 * h * (v - 50)
                - 36 * n ** 4 * (v + 77) - gl * (v - el)
            ) / C,
            q * (am * (1 - m) - bm * m),
            q * (ah * (1 - h) - bh * h),
            q * (an * (1 - n) - bn * n),
        ]

    tt = np.arange(round(15 / dt) + 1) * dt
    vv = np.empty((len(tt), N))
    y = initial
    for a, b, stim in [(0.0, WIDTH, AMP), (WIDTH, 15.0, 0.0)]:
        idx = (tt >= a - 1e-10) & (tt <= b + 1e-10)
        sol = solve_ivp(
            lambda t, z: fun(t, z, stim),
            (a, b),
            y,
            method="DOP853",
            rtol=2e-9,
            atol=1e-10,
            dense_output=True,
        )
        assert sol.success
        vv[idx] = sol.sol(np.clip(tt[idx], a, b))[:N].T
        y = sol.y[:, -1]
    arr = np.full(N, np.nan)
    for j in range(N):
        ix = np.flatnonzero((vv[:-1, j] < -20) & (vv[1:, j] >= -20))
        if len(ix):
            k = ix[0]
            arr[j] = (k + (-20 - vv[k, j]) / (vv[k + 1, j] - vv[k, j])) * dt
    return arr, vv.max(axis=0), vv
