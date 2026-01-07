import math
from dataclasses import dataclass


@dataclass(frozen=True)
class SSIGParams:
    eps: float = 1e-12
    beta: float = 1.0
    tol_f: float = 1e-12
    tol_dx: float = 1e-12
    max_abs_x: float = 1e12
    max_abs_dx: float = 1e12
    deriv_floor: float = 1e-12
    c: float = 0.999999


def f(case: str, x: float) -> float:
    if case == "x2_minus_2":
        return x * x - 2.0
    if case == "x2_plus_1":
        return x * x + 1.0
    if case == "x4_plus_1":
        return x * x * x * x + 1.0
    if case == "x2_plus_1e-6":
        return x * x + 1e-6
    raise ValueError(f"Unknown case: {case}")


def df(case: str, x: float) -> float:
    if case == "x2_minus_2":
        return 2.0 * x
    if case == "x2_plus_1":
        return 2.0 * x
    if case == "x4_plus_1":
        return 4.0 * x * x * x
    if case == "x2_plus_1e-6":
        return 2.0 * x
    raise ValueError(f"Unknown case: {case}")


def _finite(x: float) -> bool:
    try:
        return math.isfinite(float(x))
    except Exception:
        return False


def _clip_step(dx: float, max_abs_dx: float) -> float:
    if not _finite(dx):
        return 0.0
    if dx > max_abs_dx:
        return max_abs_dx
    if dx < -max_abs_dx:
        return -max_abs_dx
    return dx


def _clamp(x: float, lo: float, hi: float) -> float:
    if x < lo:
        return lo
    if x > hi:
        return hi
    return x


def _atanh_clamped(x: float, c: float) -> float:
    cc = float(c)
    if not _finite(cc) or cc <= 0.0:
        cc = 0.999999
    if cc >= 1.0:
        cc = 1.0 - 1e-12
    xc = _clamp(x, -cc, +cc)
    if xc >= 1.0:
        xc = 1.0 - 1e-12
    if xc <= -1.0:
        xc = -1.0 + 1e-12
    return math.atanh(xc)


def ssig_step(
    case: str,
    k: int,
    x: float,
    dx_prev: float,
    Psi_prev: float,
    params: SSIGParams = SSIGParams(),
):
    fx = f(case, x)
    dfx = df(case, x)

    d = dfx
    if not _finite(d) or abs(d) < params.deriv_floor:
        d = params.deriv_floor if dfx >= 0.0 else -params.deriv_floor

    dx_raw = -fx / d
    dx = _clip_step(dx_raw, params.max_abs_dx)
    x_next = x + dx

    r = abs(fx) + params.eps
    r_next = abs(f(case, x_next)) + params.eps

    q = (r + params.eps) / (r_next + params.eps)
    if not _finite(q) or q <= 0.0:
        q = params.eps

    p = (abs(dx) + params.eps) / (abs(dx_prev) + params.eps) if k > 1 else 1.0
    if not _finite(p) or p <= 0.0:
        p = 1.0

    z = p * (q**params.beta)
    if not _finite(z) or z <= 0.0:
        z = 1.0

    a = (q - 1.0) / (q + 1.0)
    if not _finite(a):
        a = 0.0
    if a >= 1.0:
        a = 1.0 - 1e-12
    if a <= -1.0:
        a = -1.0 + 1e-12

    s = (z - 1.0) / (z + 1.0)
    if not _finite(s):
        s = 0.0
    if s >= 1.0:
        s = 1.0 - 1e-12
    if s <= -1.0:
        s = -1.0 + 1e-12

    u = _atanh_clamped(a, params.c)
    v = _atanh_clamped(s, params.c)

    R = math.sqrt(u * u + v * v)
    Psi = 0.5 * (u * u + v * v)

    dx_perm = a * dx_raw
    if not _finite(dx_perm):
        dx_perm = 0.0

    event = "ROAM"
    horizon = 0
    closed = 0

    if not _finite(x_next) or abs(x_next) >= params.max_abs_x:
        event = "HORIZON"
        horizon = 1

    if abs(f(case, x_next)) <= params.tol_f or abs(dx) <= params.tol_dx:
        event = "CLOSED"
        closed = 1

    if horizon == 1 and closed == 1:
        event = "HORIZON"

    if horizon == 0 and (not _finite(dx_raw) or abs(dx_raw) >= params.max_abs_dx):
        event = "ESCAPE"

    row = {
        "k": k,
        "event": event,
        "x": x,
        "x_next": x_next,
        "r": r,
        "r_next": r_next,
        "dx": dx,
        "dx_raw": dx_raw,
        "dx_perm": dx_perm,
        "q": q,
        "p": p,
        "z": z,
        "a": a,
        "s": s,
        "u": u,
        "v": v,
        "R": R,
        "Psi": Psi,
        "horizon": horizon,
        "closed": closed,
    }
    return row, x_next, dx, Psi
