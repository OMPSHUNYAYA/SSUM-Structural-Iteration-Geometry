# ⭐ Shunyaya Structural Iteration Geometry (SSIG) — Quickstart

**Deterministic • Structural Observability • Event Classification • Regime Analysis • Reproducible Iteration Traces**

---

## WHAT YOU NEED

SSIG is intentionally minimal, deterministic, and implementation-neutral.

**Requirements**

- Python 3.9+
- Standard library only (no external dependencies)

Everything is:

- deterministic  
- offline  
- reproducible  
- identical across machines  

No randomness.  
No optimization heuristics.  
No adaptive convergence tuning.

---

## MINIMAL PROJECT LAYOUT

A minimal SSIG release contains:

    /SSIG
      ssig.py
      sic_ssig_runner.py
      ssig_plot.py
      README.md
      Quickstart.md

Optional generated outputs (not committed):

    /outputs
      *.csv

    /plots
      *.png

No build step.  
No compilation.  
No external libraries.

---

## ONE-MINUTE MENTAL MODEL

SSIG does not try to solve equations.

SSIG observes how iteration behaves **structurally**.

Classical iteration asks:

- “Did we converge?”
- “Did we fail?”

SSIG asks:

- “Was motion structurally permitted?”
- “Did structure stabilize, stall, oscillate, or escape?”
- “What structural regime does this equation occupy?”

Iteration is treated as **motion under structure**, not blind computation.

---

## WHAT SSIG TRACKS (PER ITERATION)

At each step `k`, SSIG records a structural state:

`S_k = (x, r, dx_raw, dx, dx_perm, a, s, u, v, R, Psi)`

Where:

- `x` → state value  
- `r` → residual (`r = f(x)`)  
- `dx_raw` → proposed displacement from the underlying rule  
- `dx` → actual displacement taken by the underlying rule  
- `dx_perm` → structurally permitted motion projection  
- `a` → alignment (structural permission)  
- `s` → structural stress (resistance with memory)  
- `u` → permitted-motion channel  
- `v` → resisted-motion channel  
- `R` → structural radius  
- `Psi` → structural potential  

These quantities are **observed, not tuned**.

---

## STRUCTURAL ITERATION IN ONE LINE

Newton proposes motion.  
SSIG observes whether structure permits, resists, stalls, oscillates, or collapses that motion — and classifies the outcome.

---

## CANONICAL STRUCTURAL DEFINITIONS

SSIG uses:

- a bounded structural layer (`a`, `s`)
- an unbounded geometric observability layer (`u`, `v`)

**Per-step primitives**

Let:

- `r_k = f(x_k)`  
- `dx_raw_k = proposed step from the underlying rule`  
- `dx_k = actual step taken`  

In canonical SSIG (observation mode):

- `dx_k = dx_raw_k`  
- `x_{k+1} = x_k + dx_raw_k`  

**Constants**

- `eps   > 0`  
- `beta >= 0`  
- `c in (0, 1)`  

**Residual improvement ratio**

`q_k = (|r_{k-1}| + eps) / (|r_k| + eps)`

**Step memory ratio**

`p_k = (|dx_k| + eps) / (|dx_{k-1}| + eps)`

**Alignment (permission)**

`a_k = (q_k - 1) / (q_k + 1)`

**Structural stress**

`z_k = p_k * (q_k^beta)`  
`s_k = (z_k - 1) / (z_k + 1)`

**Channel mapping**

`u_k = atanh(clamp(a_k, -c, +c))`  
`v_k = atanh(clamp(s_k, -c, +c))`

**Structural observables**

`R_k   = sqrt(u_k^2 + v_k^2)`  
`Psi_k = 0.5 * (u_k^2 + v_k^2)`

The structurally permitted motion projection is:

`dx_perm_k = a_k * dx_raw_k`

This projection is **observed, not used** to advance the state.

Iteration is observed as motion in structural geometry, not numerical success or failure.

---

## EVENT-BASED OBSERVATION (CORE IDEA)

Each iteration emits **exactly one** structural event:

- **CLOSED** — structurally permitted and stabilized motion  
- **STALL** — permission withdrawn while motion continues  
- **ROAM** — bounded non-closure  
- **HORIZON** — structural boundary encounter  
- **ESCAPE** — intrinsic non-closure  
- **SIC** — Structural Iteration Collapse  

Iteration does not “fail.”  
It **transitions structurally**.

---

## CANONICAL EXECUTION SEMANTICS (IMPORTANT)

- Event is the **single source of truth**
- Counters are derived only from emitted events
- SSIG may terminate early when a terminal regime is reached

**Terminal events**

- CLOSED  
- SIC  
- ESCAPE  

**HORIZON** is a boundary observation, not a terminal event.  
Canonical SSIG runs may continue after HORIZON to preserve full structural observability unless an explicit stop-on-horizon policy is chosen.

Once a terminal event is emitted, the run stops deterministically — even if `--steps` is larger.

This is intentional.

SSIG answers:

“What structurally happened?”

not

“How many iterations can we force?”

---

## RUNNING THE CANONICAL ANALYSIS

From the project directory:

`python sic_ssig_runner.py --case x2_plus_1 --x0 1.0 --steps 25`

This produces:

- a per-step structural trace (CSV)
- exactly one structural event per emitted step
- a final regime summary

If a terminal regime is reached early, fewer rows are emitted.

Save output as CSV:

`python sic_ssig_runner.py --case x2_plus_1 --x0 1.0 --steps 25 --out outputs\x2_plus_1_trace.csv`

---

## GENERATING STRUCTURAL PLOTS (OPTIONAL)

SSIG does not ship plots.  
Plots are derived, reproducible artifacts.

To generate plots from saved CSVs:

`python ssig_plot.py --in outputs\x2_plus_1_trace.csv --out_dir plots`

The plot script:

- auto-scales axes  
- handles constant series safely  
- applies log scale when structurally appropriate  
- visualizes regimes via event bands  
- never alters underlying data  

---

## STRUCTURAL REGIMES (HIGH-LEVEL)

Each run deterministically occupies one or more regimes:

- **CLOSED** — structural viability  
- **STALL** — permission withdrawal  
- **ROAM** — bounded non-closure  
- **HORIZON** — boundary-dominated motion  
- **ESCAPE** — intrinsic non-closure  

Different initial conditions may lead to different regimes.  
This variation is **structural information**, not noise.

---

## DETERMINISM GUARANTEE

For identical inputs:

`(case, x0, steps, beta, eps, clamp)`

SSIG guarantees:

- identical structural traces  
- identical event sequences  
- identical termination step  
- identical regime classification  

No randomness.  
No machine dependence.

---

## WHAT SSIG IS — AND IS NOT

**SSIG is:**

- a structural geometry of iteration  
- an observability framework  
- a deterministic explanation of solver behavior  

**SSIG is not:**

- a root-finder  
- a convergence accelerator  
- a numerical optimizer  
- a replacement for classical solvers  

SSIG does not change arithmetic.  
It reveals structure.

---

## ONE-LINE SUMMARY

SSIG lets you deterministically observe how equations move, resist, stall, oscillate, stabilize, collapse, or escape under iteration — classifying mathematics by structure, not by “success” or “failure.”
