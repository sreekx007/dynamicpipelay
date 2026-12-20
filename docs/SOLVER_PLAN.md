# Basic solver development plan (Phase 1)

Status: **draft for review** · Created 2026-12-21 · Decisions referenced as D-xxx are in
[`DECISIONS.md`](DECISIONS.md). Benchmark IDs are in [`BENCHMARKS.md`](BENCHMARKS.md).

## 1. Scope

**In Phase 1:** a 3D corotational beam solver for a single pipe line with fixed, pinned and
prescribed-motion boundary conditions; Newton–Raphson statics; HHT-α dynamics; gravity, buoyancy,
current and Morison loads; seabed penalty contact with friction; prescribed top-end (vessel) motion.

**Not in Phase 1:** stinger rollers and tensioner (Phase 2), rigid PLET/ILT bodies (Phase 3),
plasticity, irregular-sea RAO coupling beyond a prescribed time series, visualiser, ML.

The Phase 1 gate is the de Vries J-lay static case against Offpipe (M4 in BENCHMARKS.md) plus the
classical static and dynamic benchmarks S1–S2 and D1–D3.

## 2. Architecture

```
             case input (dict / YAML)
                       │
                       ▼
 ┌──────────── Model (immutable) ─────────────┐
 │ nodes x0 (n×3), elements (e×2), sections,  │
 │ reference orientation vectors, BCs, loads, │
 │ contact surfaces, environment              │
 └───────────────────────┬────────────────────┘
                         │
                         ▼
 ┌──────────── State (per step) ──────────────┐
 │ u (n×3), q (n×4 quaternions), v, ω, a, α̇,  │
 │ element reference local DOFs p_l0, contact │
 │ history (stick points, active flags)       │
 └───────────────────────┬────────────────────┘
                         │  residual(state) → R, K
                         ▼
   ┌──────── assembly.residual_and_tangent ───────┐
   │ for each element  : core.element  → f_int, K_t│
   │ for each load     : loads.*       → f_ext, K_q│
   │ for each contact  : contact.*     → f_c,  K_c │
   │ dynamics (M6+)    : inertia/damp  → f_in, M, C│
   └───────────────────────┬──────────────────────┘
                           ▼
   solvers.static (NR + load stepping)  /  solvers.dynamic (HHT-α + NR)
                           │
                           ▼
            results (NPZ + JSON metadata for now, D-014)
```

Design rules:

- Element, load and contact routines are **pure functions of state** that return
  (force, tangent). That makes finite-difference tangent checks easy and later batching possible.
- Write element routines so they can be vectorised over many elements (NumPy batch) from the
  start. Hot loops move to Numba or C only after profiling (D-011).
- Rotation handling lives only in `core/rotations.py`. Elements receive rotation matrices or
  quaternions, never Euler angles.

## 3. Formulation summary

### 3.1 State and rotation update (D-004)

- Each node has 6 DOFs. The translational state is the total displacement u. The rotational state
  is a unit quaternion q (scalar first).
- A Newton iteration returns a correction Δd = [Δu, Δα] per node. Translations add:
  u ← u + Δu. Rotations compose spatially: q ← exp(Δα) ⊗ q, using the exact exponential map,
  then renormalise.
- Element triads: T = R(q₁), U = R(q₂) (each multiplied by its stored reference rotation).
  E comes from the chord direction e₁ and the mean nodal rotation (Spurrier), following
  de Vries (2019) §2.1 and Hop (2024) eqs. 4.7–4.8.

### 3.2 Corotational element (D-001, D-005)

Per element, following Hop (2024) Algorithm 1:

1. Current chord: e₁ = (x₂₁ + d₂₁)/L, with L the current length and L₀ the initial length.
2. Nodal triads T, U from the nodal quaternions. Mean rotation R̄ between them. e₂, e₃ from R̄ and e₁.
3. Local DOFs p_l = [ψ₁, θ₁, φ₁, u_l, ψ₂, θ₂, φ₂] from the triad dot products (de Vries eq. 3),
   minus the stored stress-free values p_l0. This allows initially curved geometry (S2) and
   pre-bent pipe to be stress-free at the start.
4. Local forces from the linear-elastic local stiffness (GJ, EIy, EIz, EA). A section can later be
   replaced by a moment–curvature or fibre model without changing the corotational layer.
5. Transformation B (7×12) as in Hop eqs. 4.10–4.12.
6. Global internal force:
   - **variant A (default, D-005):** F_g = Rᵀ K_mat p_l, with R = blockdiag(E, T, E, U)
     and the 12×7 K_mat (Hop eq. 4.16);
   - **variant B (cross-check):** F_g = Bᵀ F_l with the 7×7 local stiffness (de Vries eq. 5).
7. Tangent: K_t = Rᵀ K_mat B + K_geo (Hop eq. 4.18), or BᵀK_lB + K_geo for variant B
   (Crisfield 1997).

Mesh refinement is the default way to capture curvature peaks. Second-order element terms are a
later option.

### 3.3 Statics (M3)

- Load control with adaptive increments. A step is cut back on divergence (halving, at most
  8 cuts) and grown after fast convergence.
- Full Newton–Raphson with the consistent tangent. Convergence when the relative residual
  ‖R‖/‖F_ext‖ < 1e-8 and the relative correction ‖Δd‖/‖d‖ < 1e-8, with an energy-norm check
  as a guard.
- Prescribed displacements and rotations are applied incrementally, as Dirichlet conditions in
  the reduced system.
- Displacement control (single DOF) for limit points. Arc length is deferred unless S3 needs it.
- Staged initialisation (M5) for pipelay configurations, adapted from Hop (2024) §4.5.

### 3.4 Dynamics (M6; D-006, D-007, D-008)

HHT-α with the standard sign (α_H ∈ [−1/3, 0], β = (1 − α_H)²/4, γ = ½ − α_H):

```
M a_{n+1} + (1+α_H)[F_int(d_{n+1}) + C v_{n+1}] − α_H[F_int(d_n) + C v_n]
          = (1+α_H) F_ext(t_{n+1}) − α_H F_ext(t_n)

K̂ = M/(βΔt²) + (1+α_H)[γ C/(βΔt) + K_t − K_ext]
```

- Translations use the standard Newmark update.
- Rotations: recommended option A for D-007. The incremental rotation vector over the step is
  the Newmark "displacement", and angular velocity and acceleration are spatial vectors updated
  consistently with the multiplicative rotation update (Simo & Vu-Quoc 1988; Crisfield 1997
  Ch. 24). Full detail goes in `docs/modules/dynamics_hht.md` before coding.
- Mass (D-008): lumped translational mass m·L/2 per node, plus lumped rotary inertia per node.
  The material tensor J_mat = diag(ρI_p, ρI, ρI)·L/2 is rotated with the nodal triad. The inertia
  moment is J ω̇ + ω × (J ω).
- Damping: optional Rayleigh, or stiffness-proportional damping on deformation only
  (Grange 2024 §4), to suppress axial high-frequency noise without damping rigid motion.
- Monitor kinetic, strain and potential energy every step. Cut Δt back on non-convergence.

### 3.5 Loads (M4, M7)

- Distributed loads (gravity, buoyancy, current drag) become kinematically equivalent nodal
  forces and moments with their load-stiffness matrix (de Vries §3, eqs. 14–20).
- Buoyancy (D-009): effective-weight approach. Partially submerged elements use
  length-weighted weight (Hop eq. 4.34). Wall tension is recovered in `post/forces.py`.
- Morison (M7): normal relative velocity and acceleration. Drag (Cd), added mass (Ca, also added
  to M and the tangent) and Froude–Krylov (de Vries eq. 34).
- Waves (M7): Airy regular waves (finite-depth form) with Wheeler stretching optional; current
  profile versus depth; a prescribed vessel/top-end motion time series with ramping.

### 3.6 Seabed contact (M5; D-010)

- Penalty normal force per node: N = k_n · max(−gap, 0), with gap measured from the pipe outer
  surface (z_node − D_o/2 − z_seabed).
- Friction: regularised Coulomb in the seabed plane (axial and lateral, unlike Hop), elastic
  stick with a stored stick point and return mapping to slip. Tangent per de Vries eqs. 46–49.
- The contact state is frozen within an iteration and updated between iterations, with a
  "previous contact" latch (Hop Alg. 2) and load sub-stepping when contact status changes a lot.

## 4. Milestones

Each milestone follows the module workflow in `CLAUDE.md`: algorithm and diagram document first,
then code, then tests and benchmarks.

| M | Module(s) | Deliverables | Gate (must pass) |
|---|---|---|---|
| **M1** | `core/rotations.py` | skew, exp/log maps (quaternion and matrix), quaternion product/conjugate, quat↔matrix (Spurrier), Rodrigues, mean rotation, tangent operator T(θ) and inverse; `docs/modules/rotations.md` | Identities and round trips; small (θ → 0) and near-π angles; composition order; T(θ) by finite difference |
| **M2** | `core/element.py` | Corotational element, variants A and B, stress-free reference handling, local force recovery; `docs/modules/element.md` | E0-1 to E0-4; FD tangent for both variants; A and B agree to small rotations |
| **M3** | `core/mesh.py`, `core/assembly.py`, `solvers/static.py` | Model and state objects, DOF map, sparse assembly, BCs, NR with adaptive load stepping, displacement control, basic results dump | S1, S2 (S3 optional) |
| **M4** | `loads/distributed.py`, `loads/hydrostatic.py` | Gravity, effective buoyancy, partial submergence, static uniform current drag, load stiffness; effective/wall tension in `post/forces.py` | M1 catenary, M2 buoyancy cantilever; FD check of load stiffness |
| **M5** | `contact/seabed.py`, static initialisation | Seabed penalty contact with friction, staged J-lay initialisation | **M4 J-lay vs Offpipe** (Phase 1 static gate) |
| **M6** | `solvers/dynamic.py` | Lumped mass and rotary inertia, damping options, HHT-α with SO(3) update (D-007), energy monitor, time-step control | D1 (including the Newmark negative test), D2, D3, D5 (D4 optional) |
| **M7** | `loads/morison.py`, `loads/waves.py`, `bodies/vessel.py` | Morison with added mass, Airy waves, current, prescribed top-end motion | MD1, MD2 (Phase 1 dynamic gate) |

Suggested order of work inside a milestone: write the module document, then write the tests from
the benchmark table (expected to fail), then the code.

## 5. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Sign or ordering errors in B, K_geo or the triad update | Variant A/B cross-check, FD tangent tests, E0-1 rigid-rotation test on every commit |
| Rotation drift or singularities | Quaternions, exact exponential map, renormalisation (D-004) |
| Dynamic instability for large rotations | HHT-α with α_H < 0 (D-006); D1 negative test with plain Newmark as a guard |
| Stiff axial modes forcing small Δt or noise | Stiffness-proportional deformation damping; HHT dissipation; energy monitor |
| Contact chatter and slow convergence | Contact latch, sub-stepping, penalty chosen relative to EA/L, contact-status change counter |
| Python too slow for long or batch runs | Batch element computations in NumPy from M2; profile before Numba or C |
| Mismatch with Offpipe/OrcaFlex from formulation differences (buoyancy, seabed model) | Compare like with like (effective vs wall tension); record model differences in each benchmark report |

## 6. Questions for the project owner

1. Confirm the proposed decisions D-004 to D-011 in `DECISIONS.md`, or mark the ones to change.
2. Choose D-007 (rotational dynamics): option A is recommended for Phase 1.
3. Which OrcaFlex version and licence access will be used for Phase 2 benchmarking?
4. Licence for the repository (D-012).
