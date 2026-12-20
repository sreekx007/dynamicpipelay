# Conventions

Status: **proposed** (confirm before M1 code starts).

## Units

SI throughout the code: m, kg, s, N, Pa, rad. Inputs given in inches, mm, te or degrees are
converted at the input boundary, and outputs at the reporting boundary only.

## Global axes

- Right-handed global frame (X, Y, Z). **Z points up.**
- Z = 0 at mean sea level. The seabed lies at Z = −WD (water depth), positive WD.
- X runs along the nominal lay direction, from the touchdown area towards the vessel.
- Gravity acts in −Z with g = 9.80665 m/s².
- Wave and current headings are measured anticlockwise from +X, in the direction the waves travel
  (going to). Confirm against the OrcaFlex convention before benchmarking.

Plots of 2D pipe profiles use Z up directly. The `invert_yaxis()` rule from the slay_overbend
toolchain applies only where depth is plotted as positive downward.

## Element local frame

- Local x along the chord from node 1 to node 2 (e₁).
- Local y and z are the section principal axes (e₂, e₃), set by the element triad E.
- Local DOFs (Crisfield): [ψ₁, θ₁, φ₁, u_l, ψ₂, θ₂, φ₂], the rotations about local x, y, z at
  each node, and the axial elongation u_l = L − L₀.

## Rotations

- Nodal orientations are stored as **unit quaternions** q = [w, x, y, z] (scalar first).
- Rotation increments are spatial (applied on the left): R_{n+1} = ΔR(Δα) R_n, where Δα is the
  incremental spin vector in global axes.
- ΔR is computed with the exact exponential map (closed-form Rodrigues), never first-order.
- Quaternions are renormalised after each update. Matrix-to-quaternion conversion uses Spurrier's
  algorithm.

## Time integration (HHT-α)

The code uses the **standard HHT sign**: α_HHT ∈ [−1/3, 0], β = (1 − α_HHT)²/4,
γ = ½ − α_HHT. Hop (2024) and some codes use α = −α_HHT ∈ [0, 1/3], so map values when
comparing. α_HHT = 0 recovers trapezoidal Newmark, which is unstable for large rotations
(Foti 2014). Default: α_HHT = −0.05.

## Forces and tension

- Tension positive. Compression negative.
- **Effective tension** (Archimedes approach) is the primary axial output. **Wall tension** is
  derived as N_wall = N_eff − p_e·A_e + p_i·A_i (Sparks), with external and internal pressures
  p_e, p_i positive and A_e, A_i the external and internal section areas. Checked against OrcaFlex
  output during Phase 2.
- Bending moment and curvature are reported as vectors in element local axes and as magnitudes.

## Naming

- Arrays: `x0` initial nodal positions (n×3), `u` displacements (n×3), `q` quaternions (n×4),
  `v`, `w` translational and angular velocities, `a`, `alpha` accelerations.
- Global DOF ordering per node: [ux, uy, uz, θx, θy, θz], with node-major numbering.
