# Roadmap

Each phase ends with a benchmark gate from [`BENCHMARKS.md`](BENCHMARKS.md). A phase does not
start until the previous gate passes.

| Phase | Scope | Gate |
|---|---|---|
| **0. Initialise** ✅ | Repo structure, references, conventions, decision log, plans | This commit |
| **1. Basic solver** | Rotations, corotational element, statics, hydrostatic loads, seabed contact, HHT-α dynamics, Morison, prescribed top-end motion. Milestones M1–M7 in [`SOLVER_PLAN.md`](SOLVER_PLAN.md) | Classical static and dynamic benchmarks pass; de Vries J-lay static case reproduced against the Offpipe values |
| **2. S-lay and OrcaFlex** | Vessel/stinger rigid body, roller contact at arbitrary points, staged S-lay initialisation, effective/wall tension output, DNV checks | Static S-lay overbend vs the in-house Abaqus overbend cases; static and regular-wave S-lay vs OrcaFlex |
| **3. PLET/ILT bodies** | 6-DOF rigid bodies with mass, CoG/CoB offsets, added mass, drag and slamming, connected through stiff transition elements; passage over the stinger, splash zone, landing | OrcaFlex comparison for ILT passage and PLET laydown (global tension, curvature envelope, structure motions) |
| **4. Visualiser** | Results file format, PyVista development viewer, browser three.js review viewer | Plays back Phase 1–3 cases with linked time histories |
| **5. Batch and ML** | Design-of-experiments runner, provenance, surrogate models, Bayesian optimisation of installation parameters | Surrogate error on held-out runs within agreed tolerance |

## Later options (not scheduled)

- Fibre-section J2 plasticity in the overbend, reusing the `nlfea_v4` material routines.
- Irregular seas with vessel RAOs and coupled DP/tensioner control.
- Performance: Numba or C kernels for element loops, modified Newton near convergence.
- Consistent quaternion inertia (Grange & Bertrand 2024) if lumped rotary inertia proves inadequate.
