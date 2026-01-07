import argparse
import csv
import math
from pathlib import Path

import matplotlib.pyplot as plt


def _to_float(x, default=None):
    try:
        return float(x)
    except Exception:
        return default


def _read_trace(csv_path: Path):
    rows = []
    with csv_path.open("r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for r in reader:
            rows.append(r)
    if not rows:
        raise SystemExit(f"Empty trace: {csv_path}")
    return rows


def _event_bands(ax, k, event):
    if not k:
        return
    segments = []
    start = 0
    cur = event[0]
    for i in range(1, len(event)):
        if event[i] != cur:
            segments.append((start, i - 1, cur))
            start = i
            cur = event[i]
    segments.append((start, len(event) - 1, cur))

    ax.set_xlim(min(k), max(k))
    ax.set_ylim(0, 1)
    ax.set_yticks([])
    ax.set_ylabel("events")

    for (s, e, label) in segments:
        k0 = k[s]
        k1 = k[e]
        ax.axvspan(k0, k1, alpha=0.12)
        ax.text((k0 + k1) * 0.5, 0.5, str(label), ha="center", va="center", fontsize=9)

    ax.grid(True, axis="x", alpha=0.25)


def _safe_logy(ax):
    ax.set_yscale("log")
    ax.grid(True, which="both", alpha=0.25)


def _plot_stack(csv_path: Path, out_dir: Path):
    rows = _read_trace(csv_path)

    k = [_to_float(r.get("k")) for r in rows]
    event = [r.get("event", "") for r in rows]

    x = [_to_float(r.get("x")) for r in rows]
    rabs = [abs(_to_float(r.get("r"), 0.0)) for r in rows]
    dxraw = [abs(_to_float(r.get("dx_raw"), 0.0)) for r in rows]
    dxperm = [abs(_to_float(r.get("dx_perm"), 0.0)) for r in rows]
    dx = [abs(_to_float(r.get("dx"), 0.0)) for r in rows]
    q = [_to_float(r.get("q")) for r in rows]
    a = [_to_float(r.get("a")) for r in rows]
    s = [_to_float(r.get("s")) for r in rows]
    u = [_to_float(r.get("u")) for r in rows]
    v = [_to_float(r.get("v")) for r in rows]
    R = [_to_float(r.get("R")) for r in rows]
    Psi = [_to_float(r.get("Psi")) for r in rows]

    fig, axes = plt.subplots(
        12, 1, figsize=(14, 11), sharex=True, constrained_layout=True
    )
    fig.suptitle(csv_path.stem)

    _event_bands(axes[0], k, event)

    axes[1].plot(k, x)
    axes[1].set_ylabel("x")
    axes[1].grid(True, alpha=0.25)

    axes[2].plot(k, rabs)
    axes[2].set_ylabel("abs(r)")
    _safe_logy(axes[2])

    axes[3].plot(k, dxraw)
    axes[3].set_ylabel("abs(dx_raw)")
    _safe_logy(axes[3])

    axes[4].plot(k, dxperm)
    axes[4].set_ylabel("abs(dx_perm)")
    _safe_logy(axes[4])

    axes[5].plot(k, dx)
    axes[5].set_ylabel("abs(dx)")
    _safe_logy(axes[5])

    axes[6].plot(k, q)
    axes[6].set_ylabel("q")
    _safe_logy(axes[6])

    axes[7].plot(k, a)
    axes[7].set_ylabel("a")
    axes[7].grid(True, alpha=0.25)

    axes[8].plot(k, s)
    axes[8].set_ylabel("s")
    axes[8].grid(True, alpha=0.25)

    axes[9].plot(k, u)
    axes[9].set_ylabel("u")
    axes[9].grid(True, alpha=0.25)

    axes[10].plot(k, v)
    axes[10].set_ylabel("v")
    axes[10].grid(True, alpha=0.25)

    axes[11].plot(k, R)
    axes[11].set_ylabel("R")
    _safe_logy(axes[11])

    axes[11].set_xlabel("k")

    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{csv_path.stem}_stack.png"
    fig.savefig(out_path, dpi=160)
    plt.close(fig)
    return out_path


def _plot_uv(csv_path: Path, out_dir: Path):
    rows = _read_trace(csv_path)

    u = [_to_float(r.get("u")) for r in rows]
    v = [_to_float(r.get("v")) for r in rows]

    fig, ax = plt.subplots(figsize=(8, 8), constrained_layout=True)
    ax.set_title(f"{csv_path.stem} (u,v)")
    ax.plot(u, v, marker="o")
    ax.set_xlabel("u")
    ax.set_ylabel("v")
    ax.grid(True, alpha=0.25)

    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{csv_path.stem}_stack_uv.png"
    fig.savefig(out_path, dpi=160)
    plt.close(fig)
    return out_path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--in",
        dest="inputs",
        nargs="+",
        required=True,
        help="One or more SSIG trace CSV files",
    )
    ap.add_argument("--outdir", default="outputs", help="Output directory")
    args = ap.parse_args()

    out_dir = Path(args.outdir)

    for p in args.inputs:
        csv_path = Path(p)
        p1 = _plot_stack(csv_path, out_dir)
        p2 = _plot_uv(csv_path, out_dir)
        print(f"WROTE {p1.as_posix()}")
        print(f"WROTE {p2.as_posix()}")


if __name__ == "__main__":
    main()
