# Grange & Bertrand (2024): quaternion corotational beam, dynamics

`Grange2024dyn` · IJSS 302, 112975 · doi:10.1016/j.ijsolstr.2024.112975 · open access (CC BY).
Companion static paper: `Grange2024stat` (IJSS 293, 112746).

## Summary

A corotational beam that uses quaternions for every rotation step: rigid frame, nodal rotations,
and their time derivatives. The motion splits into rigid displacement U_g and rotation q_e, plus
local deformation u_d (6 DOFs). Velocity and acceleration are written in quaternion form, giving
a mass matrix plus explicit Coriolis and centrifugal terms. The dynamic tangent is approximated
(mass term only), which keeps convergence good though not quadratic. Implemented in MATLAB
(ATL4S), with Newmark β = ¼, γ = ½.

## What we take

| Topic | Section / eq. | Use in this project |
|---|---|---|
| Quaternion algebra | App. A–B, eqs. A.1–A.9, B.10–B.11 | Left/right product matrices Q_L, Q_R. Rotation matrix from Q_L Q_R(q̄). Quaternion rate from spatial or body angular velocity. Basis for `core/rotations.py` |
| Kinematic chain | §2.1.2, eqs. 8–9 | Global 12 DOFs → 15 (quaternions + norm) → 15 internal → 6 deformational. Each step has a linearisation operator (Ã, D⁻¹, L). Only the final global spin update is additive |
| Inertia terms | §2.3–3.2, eqs. 15–24 | Coriolis term (factor 4 = 2 from Coriolis × 2 from the quaternion derivative) and centripetal term. Section integrals need only Aρ, Iyρ, Izρ. An equivalent rectangular section allows 2×2×4 Gauss quadrature (eqs. 35–37) |
| Damping | §4, eq. 38 | Stiffness-proportional viscous damping η·K_p acts only on deformation, not rigid motion. Useful for axial high-frequency noise |
| Dynamic tangent | §5, eqs. 39–41 | K̃ = c_a·(mass term) + c_v·η·K + c_u·K. Dropping the gyroscopic derivatives costs a few iterations but no accuracy |

## Benchmarks reusable here (dynamic, with energy histories)

1. Rigid bike wheel with gyroscopic moment: analytical solution (Phase 3, rigid bodies).
2. Flexible "flying spaghetti" beam (Simo & Vu-Quoc 1988): EA = GA = 1000, EI = GJ = 500, Aρ = 1,
   Jρ = [20, 10, 10], 10 elements, Δt = 0.05 s, T = 15 s.
3. Same beam with end disks (Le et al. 2014).
4. Right-angle beam: EA = GA = 1e6, EI = GJ = 1e3, Aρ = 1, Jρ = [20, 10, 10], Δt = 0.25 s.
   Known loss of convergence near t = 45 s at Δt = 0.25 (also reported by Jelenić & Crisfield 1998).
5. Lee's frame (dynamic): L = 12 m, section 0.3 × 0.2 m, E = 210 GPa, ρ = 7850 kg/m³,
   3 MN triangular pulse over 0.2 s, Δt = 0.01 s.
6. Rotating beam with lateral impact: gyroscopic whirl above and below the first bending frequency.
7. Ring with large rotations (Le et al. 2014).

## Relevance

Quaternion storage of nodal orientations avoids singularities and drift. This is adopted for
`core/rotations.py` (D-004). The full quaternion element is kept as an alternative inertia
formulation if the lumped/rotary-inertia approach proves inadequate for ILT/PLET roll dynamics.
