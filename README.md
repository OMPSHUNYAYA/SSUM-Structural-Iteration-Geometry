# ⭐ Shunyaya Structural Iteration Geometry (SSIG)

**Reinterpreting Iteration, Non-Closure, and Failure Through Structural Geometry**

![GitHub stars](https://img.shields.io/github/stars/OMPSHUNYAYA/SSUM-Structural-Iteration-Geometry?style=flat&color=brightgreen)
![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-brightgreen.svg)

**Deterministic • Structural Observability • Event Classification • Regime Analysis • Reproducible Iteration Traces**

---

## 🔎 What Is SSIG?

Shunyaya Structural Iteration Geometry (SSIG) is a deterministic mathematical framework that observes how iterative processes behave **structurally**, rather than judging them by convergence alone.

SSIG does not attempt to solve equations.

Instead, it classifies how equations behave when iterated:

- whether motion is structurally permitted or resisted  
- whether structure stabilizes, oscillates, collapses, or escapes  
- whether non-closure is intrinsic rather than numerical  

SSIG introduces **structural geometry** as a first-class mathematical object acting on iteration itself.

There are:

- no probabilistic assumptions  
- no convergence heuristics  
- no tolerance-driven termination  

Every outcome is **observed, classified, and reproducible**.

---

## 🔗 Quick Links

### **Docs**
- [Concept Flyer](docs/Concept-Flyer_SSIG_v2.1.pdf)  
- [Full Specification (PDF)](docs/SSIG_v2.1.pdf)  
- [Quickstart Guide](docs/Quickstart.md)  
- [FAQ](docs/FAQ.md)  

### **Scripts**
- [Core Structural Engine](scripts/ssig.py)  
- [Canonical Runner](scripts/sic_ssig_runner.py)  
- [Structural Plot Utility](scripts/ssig_plot.py)

---

## 🎯 Problem Statement — Why Iteration Fails Silently

Classical iterative solvers often assume:

- a real solution exists  
- convergence is the goal  
- divergence is an error  
- oscillation is numerical noise  

When these assumptions fail, solvers report:

- non-convergence  
- instability  
- poor initialization  

SSIG reframes the problem:

**Is non-convergence numerical — or structural?**

Instead of asking:

“Did we converge?”

SSIG asks:

**“What structural regime does this equation occupy?”**

---

## 📐 Structural Iteration (Core Idea)

Iteration is treated as **motion under structure**.

A solver proposes motion.  
SSIG observes whether structure permits, resists, or withdraws that motion.

Iteration is not fundamental.  
**Structure is fundamental.**

---

## 📐 Structural State (Per Iteration)

At each step `k`, SSIG records a structural state:

`S_k = (x, r, dx_raw, dx, dx_perm, a, s, u, v, R, Psi)`

Where:

- `x` → state value  
- `r` → residual (`r = f(x)`)  
- `dx_raw` → proposed displacement from the iteration rule  
- `dx` → actual displacement taken by the iteration rule  
- `dx_perm` → structurally permitted motion projection  
- `a` → alignment (structural permission)  
- `s` → structural stress (resistance with memory)  
- `u` → accepted-motion channel  
- `v` → resisted-motion channel  
- `R` → structural radius  
- `Psi` → structural potential  

All quantities are derived **deterministically — never tuned**.

---

## 📐 Canonical Structural Definitions

SSIG uses:

- a bounded structural layer (`a`, `s`)  
- an unbounded observability layer (`u`, `v`)  

Per-step primitives:

- `r_k = f(x_k)`  
- `dx_raw_k = proposed step from the iteration rule`  
- `dx_k = x_{k+1} - x_k`  
- `dx_perm_k = a_k * dx_raw_k`  

Constants:

- `eps  > 0`  
- `beta >= 0`  
- `c in (0, 1)`  

Residual improvement ratio:

`q_k = (|r_{k-1}| + eps) / (|r_k| + eps)`

Step memory ratio:

`p_k = (|dx_k| + eps) / (|dx_{k-1}| + eps)`

Alignment (permission):

`a_k = (q_k - 1) / (q_k + 1)`

Structural stress:

`z_k = p_k * (q_k^beta)`  
`s_k = (z_k - 1) / (z_k + 1)`

Channel mapping:

`u_k = atanh(clamp(a_k, -c, +c))`  
`v_k = atanh(clamp(s_k, -c, +c))`

Structural observables:

`R_k   = sqrt(u_k^2 + v_k^2)`  
`Psi_k = 0.5 * (u_k^2 + v_k^2)`

Iteration is observed as motion in structural geometry, not as numerical success or failure.

---

## 🚦 Event-Based Observation (Replacing Convergence)

Each emitted step produces exactly one structural event, such as:

- **CLOSED** — structurally permitted closure  
- **ROAM** — bounded exploratory motion  
- **STALL** — withdrawal of permission  
- **OSC** — bounded oscillatory motion  
- **HORIZON** — structural boundary encounter  
- **ESCAPE** — intrinsic non-closure  
- **SIC** — Structural Iteration Collapse  

Iteration does not fail.  
**It transitions structurally.**

---

## ✅ Benefits (Why SSIG Matters)

SSIG makes iteration **structurally explainable**, not just numerically executable.

It provides capabilities that standard numerical methods do not:

- **Explains non-convergence**  
  Distinguishes intrinsic non-closure from numerical instability or poor initialization.

- **Reframes failure as information**  
  Divergence, oscillation, and stalling become meaningful structural regimes, not errors.

- **Makes iteration behavior observable**  
  Reveals permission, resistance, saturation, and collapse during iteration — step by step.

- **Deterministic and reproducible by design**  
  Identical inputs always produce identical traces, events, and regime classifications.

- **Solver-agnostic analysis**  
  Observes structure without modifying equations or update rules.

- **Safe near boundaries**  
  Bounded structural layers prevent metric blow-up while preserving observability.

- **CI- and regression-friendly**  
  Structural traces can be compared across versions to detect behavioral drift.

- **Educationally powerful**  
  Helps learners understand *why* methods behave the way they do, not just *whether* they work.

SSIG does not compete with solvers.  
It explains what solvers cannot see.

---

## ▶️ Running SSIG (Canonical)

From the project directory:

`python scripts/sic_ssig_runner.py --case x2_plus_1 --x0 1.0 --steps 25`

This produces:

- a per-step structural trace (CSV)  
- exactly one structural event per emitted step  
- a final regime summary  

---

## ❄️ Determinism & Freeze Contract

For identical inputs:

`(case, x0, steps, beta, eps, clamp)`

SSIG guarantees:

- identical structural traces  
- identical event sequences  
- identical termination step  
- identical regime classifications  

No randomness.  
No machine dependence.

SSIG is frozen by **structure**, not by version number.

---

## 🚫 What SSIG Is Not

SSIG is not:

- a root-finder  
- a convergence accelerator  
- a numerical optimizer  
- a replacement for classical solvers  

SSIG does not compete with solvers.  
**It explains what solvers cannot see.**

---

## 📄 License & Attribution

**CC BY 4.0 — Public Research Release**

No Warranty.
Provided "as is", without warranty of any kind, express or implied.

Attribution:  
Shunyaya Structural Iteration Geometry (SSIG)

Built on:  
Shunyaya Symbolic Mathematics (SSM)  
Shunyaya Structural Universal Mathematics (SSUM)

---

## Topics

SSIG, SSUM, Structural-Mathematics, Structural-Iteration, Iterative-Methods, Deterministic-Mathematics, Structural-Geometry, Event-Based-Mathematics, Regime-Classification, Numerical-Behaviour, Structural-Observability, Explainable-Mathematics, Shunyaya


