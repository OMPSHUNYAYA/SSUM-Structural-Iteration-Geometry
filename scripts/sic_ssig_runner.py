import argparse
import csv
import math
from pathlib import Path

from ssig import SSIGParams, ssig_step


def _finite(x: float) -> bool:
    try:
        return math.isfinite(float(x))
    except Exception:
        return False


def run_case(case: str, x0: float, steps: int, out_path: Path, params: SSIGParams):
    out_path.parent.mkdir(parents=True, exist_ok=True)

    header = [
        "k",
        "event",
        "x",
        "x_next",
        "r",
        "r_next",
        "dx",
        "dx_raw",
        "dx_perm",
        "q",
        "p",
        "z",
        "a",
        "s",
        "u",
        "v",
        "R",
        "Psi",
        "horizon",
        "closed",
    ]

    counts = {
        "roam": 0,
        "stall": 0,
        "horizon": 0,
        "sic": 0,
        "osc": 0,
        "escape": 0,
        "closed": 0,
    }

    x = float(x0)
    dx_prev = 0.0
    Psi = 0.0
    max_abs_x = abs(x)
    max_R = 0.0
    max_Psi = 0.0
    stopped_early = 0

    with out_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=header)
        w.writeheader()

        for k in range(1, int(steps) + 1):
            row, x_next, dx, Psi_next = ssig_step(case, k, x, dx_prev, Psi, params)

            w.writerow({h: row.get(h, "") for h in header})

            ev = str(row.get("event", "ROAM")).lower()
            if ev in counts:
                counts[ev] += 1
            else:
                counts["roam"] += 1

            if _finite(row.get("x_next", float("nan"))):
                max_abs_x = max(max_abs_x, abs(float(row["x_next"])))
            if _finite(row.get("R", float("nan"))):
                max_R = max(max_R, float(row["R"]))
            if _finite(row.get("Psi", float("nan"))):
                max_Psi = max(max_Psi, float(row["Psi"]))

            x = x_next
            dx_prev = dx
            Psi = Psi_next

            if int(row.get("closed", 0)) == 1:
                stopped_early = 1
                break

    summary = (
        "SUMMARY,"
        f"roam={counts['roam']},"
        f"stall={counts['stall']},"
        f"horizon={counts['horizon']},"
        f"sic={counts['sic']},"
        f"osc={counts['osc']},"
        f"escape={counts['escape']},"
        f"closed={counts['closed']},"
        f"max_abs_x={max_abs_x},"
        f"max_R={max_R},"
        f"max_Psi={max_Psi},"
        f"stopped_early={stopped_early}"
    )
    print(summary)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--case", required=True, type=str)
    ap.add_argument("--x0", required=True, type=float)
    ap.add_argument("--steps", default=25, type=int)
    ap.add_argument("--out", default="", type=str)

    ap.add_argument("--tol_f", default=1e-12, type=float)
    ap.add_argument("--tol_dx", default=1e-12, type=float)
    ap.add_argument("--max_abs_x", default=1e12, type=float)
    ap.add_argument("--max_abs_dx", default=1e12, type=float)
    ap.add_argument("--beta", default=1.0, type=float)
    ap.add_argument("--eps", default=1e-12, type=float)
    ap.add_argument("--deriv_floor", default=1e-12, type=float)
    ap.add_argument("--c", default=0.999999, type=float)

    args = ap.parse_args()

    out_path = Path(args.out) if args.out else Path("outputs") / f"{args.case}_trace.csv"

    params = SSIGParams(
        eps=float(args.eps),
        beta=float(args.beta),
        tol_f=float(args.tol_f),
        tol_dx=float(args.tol_dx),
        max_abs_x=float(args.max_abs_x),
        max_abs_dx=float(args.max_abs_dx),
        deriv_floor=float(args.deriv_floor),
        c=float(args.c),
    )

    run_case(args.case, args.x0, args.steps, out_path, params)


if __name__ == "__main__":
    main()
