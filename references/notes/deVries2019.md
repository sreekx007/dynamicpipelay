# de Vries et al. (2019): pipe-laying dynamics with corotational elements

`deVries2019` · IJCMESM · doi:10.1080/15502287.2019.1644392 · open access (CC BY 4.0)

## Summary

A 3D corotational finite element model of a pipe during J-lay, implemented in C++ (FeaTure
framework). The pipe is loaded by gravity, buoyancy, Morison forces and seabed contact, and the
top end follows vessel motion computed from RAOs. The paper's new contributions are equivalent
nodal moments from buoyancy, and a corrective nodal force for the cross-section area mismatch
between adjacent elements of unequal length. Statics were validated against Offpipe.

## What we take

| Topic | Section / eq. | Use in this project |
|---|---|---|
| Element kinematics | §2.1, eqs. 1–4 | Crisfield element: 7 local DOFs (3 rotations per node + axial elongation). Two nodal triads T, U and an element triad E. Local rotations come from triad dot products (eq. 3). Triads are updated multiplicatively with the iterative spin via the Rodrigues matrix (eq. 4). E uses the mean rotation between the nodes |
| Internal force and tangent | §2.2–2.3, eqs. 5–13 | 7×7 local stiffness (GJ, 4EI/2EI, EA terms). Global force = Bᵀ F_l. Tangent = BᵀK_lB + K_geo. Full K_geo is in Crisfield (1997) |
| Distributed loads | §3, eqs. 14–20 | Kinematically equivalent nodal forces (qL/2) and moments (qL²/12, about the element axes), with the load-stiffness matrix K_q needed to keep quadratic convergence |
| Buoyancy | §4, eqs. 21–33 | Yazdchi pressure integration: distributed pressure, curvature term, capped ends. Plus the new buoyancy moments and the area-mismatch correction F4. F4 matters in deep water and with unequal element lengths |
| Hydrodynamics | §5, eqs. 34–36 | Morison on relative normal velocity and acceleration, with drag, added mass and Froude–Krylov terms |
| Waves and vessel | §6, eqs. 37–42 | Airy deep-water potential, Pierson–Moskowitz spectrum, RAO amplitude/phase per DOF |
| Contact | §7, eqs. 43–49 | Seabed penalty normal force (gap held constant within an iteration) and Coulomb friction regularised by the penalty, with stick–slip |
| Time integration | §8 | HHT-α. J-lay case: Δt = 0.1 s, 2–3 iterations per step, about 18 s for 180 s simulated with 20 elements |

## Benchmarks reusable here (see docs/BENCHMARKS.md)

- **Buoyancy-only cantilever** (§8.1): massless 100 m pipe of 12.75" × 17.5 mm, at 100 m depth,
  inclined clamp. Refined 100-element solution gives tip vertical displacement 84.54 m.
- **Area-mismatch check** (§8.2): three elements at 2000 m depth, end rotated to π/2. The summed
  buoyancy must equal Archimedes (82.8 kN vertical, 0 horizontal). Without F4 the results are wrong.
- **Static J-lay vs Offpipe** (§8.3–8.4, Tables 4–5): 200 m pipe, 50 m water depth, 20 elements,
  penalty 1e8 N/m, bottom tension 25 kN. Offpipe vs model: top tension 59.92 / 61.86 kN, max
  strain 0.1534 / 0.1539 %, departure angle 51.73 / 51.60°.
- **Dynamic J-lay** (§8.5): PM sea state, Hs = 3 m, Tz = 7 s, heading 110°. Qualitative check only:
  stick–slip at touchdown and asymmetric lateral response.

## Cautions

- Contact needs several sub-steps to converge because the on/off behaviour is highly nonlinear.
- The model's axial force is the true (wall) force because buoyancy is integrated over the surface.
  OrcaFlex reports both effective and wall tension, so compare like with like.
