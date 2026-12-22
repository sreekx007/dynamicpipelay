# Verification and validation ladder

Each case has an ID used in tests (`tests/benchmarks/test_<ID>.py`) and in module documents.
Reference values marked † are quoted from secondary sources and must be checked against the
original paper before they are used as a pass criterion.

## Level 0: element sanity (M2)

| ID | Case | Pass criterion |
|---|---|---|
| E0-1 | Rigid-body translation and finite rotation of one element (e.g. 170° about an arbitrary axis) | Internal force ‖F‖ < 1e-9 × EA |
| E0-2 | Finite-difference tangent check at a random deformed state | Central-difference relative error < 1e-6 |
| E0-3 | Small-deflection cantilever, tip force and tip moment | Matches Euler–Bernoulli to < 0.1 % (single element exact for tip moment) |
| E0-4 | Pure torsion of a straight bar | Twist = TL/GJ exactly |

## Level 1: classical static benchmarks (M3)

| ID | Case | Reference | Pass criterion |
|---|---|---|---|
| S1 | Cantilever roll-up under end moment M = 2πEI/L (full circle), plus M = πEI/L | Exact: circle of radius EI/M | Tip position error < 0.1 % of L with 10–20 elements |
| S2 | 45° bend cantilever, R = 100, unit square section, E = 1e7, G = 5e6, A = 1, I = 1/12, J = 1/6†, 8 elements, out-of-plane tip load | Bathe & Bolourchi (1979); NAFEMS 3DNLG-5. Tip displacement at 600 N ≈ (23.48, 13.50, 53.37)† (Simo & Vu-Quoc, 8 el.) | Within 1 % of reference with 8 elements |
| S3 | Lateral-torsional buckling of a right-angle frame under in-plane end moments | NAFEMS 3DNLG-3 / Argyris frame | Critical moment within 2 % |

## Level 2: marine statics (M4–M5)

| ID | Case | Reference | Pass criterion |
|---|---|---|---|
| M1 | Elastic catenary (EI → small), both ends pinned, submerged weight only | Analytical elastic catenary (Irvine) | Shape and end tensions within 0.5 % |
| M2 | Buoyancy-only massless pipe: 100 m long, 12.75" × 17.5 mm, 100 m depth, inclined clamp | de Vries (2019) §8.1: refined tip vertical displacement 84.54 m | Within 1 % (formulation differences in buoyancy noted per D-009) |
| M3 | Buoyancy resultant on a bent pipe at 2000 m depth | de Vries (2019) §8.2: ΣFz = Archimedes = 82.8 kN, ΣFx = 0 | Resultant equals Archimedes to 1e-6 relative |
| M4 | **Static J-lay vs Offpipe**: 200 m pipe, 12.75" × 17.5 mm, E = 207 GPa, ρ = 7700 kg/m³, WD 50 m, 20 elements, seabed penalty 1e8 N/m, bottom tension 25 kN, top end lifted to +10 m | de Vries (2019) Table 5: Offpipe top tension 59.92 kN, max strain 0.1534 %, departure angle 51.73° | Each within 3 % of Offpipe |

## Level 3: classical dynamic benchmarks (M6)

| ID | Case | Reference | Pass criterion |
|---|---|---|---|
| D1 | Free beam in helicoidal (near-rigid) motion: L = 8 m, 4 elements, v = 0.1 m/s, w = 0.4π m/s | Foti (2014) §5.1: analytical rigid motion, ω = 0.1π rad/s, T₀ = 0.21 J | Trajectory follows analytical solution. Energy drift < 1e-2 over the run with α_HHT = −0.05. Newmark α = 0 expected to fail (negative test) |
| D2 | Right-angle cantilever, out-of-plane triangular load at the elbow, then free vibration | Grange (2024) §6.4, after Simo & Vu-Quoc (1988). Foti (2014) §5.2 uses different properties | Elbow and tip out-of-plane histories match published curves during forced phase |
| D3 | Flexible "flying spaghetti" beam: EA = GA = 1000, EI = GJ = 500, Aρ = 1, Jρ = [20, 10, 10], 10 el., Δt = 0.05 s, T = 15 s | Simo & Vu-Quoc (1988); Grange (2024) §6.2 | Deformed shapes match. Energy conserved after load removal (no damping) |
| D4 | Lee's frame dynamic: L = 12 m, 0.3 × 0.2 m section, E = 210 GPa, ρ = 7850, 3 MN triangular pulse 0.2 s, Δt = 0.01 s | Le et al. (2014); Grange (2024) §6.5 | Point A histories match with 8–16 elements |
| D5 | Modal check: straight cantilever and pinned–pinned pipe, small amplitude | Analytical beam frequencies | First 5 frequencies within 1 % (refined mesh) |

### Level 3 input data

SI units. Each case uses the axes of its source, not necessarily the project convention.
"Assumed" marks a value or restraint that the source does not state or that has not been confirmed.
Published curves (D2–D4) have to be digitised; no tabulated values are available in these sources.

#### D1: free beam, helicoidal motion (Foti §5.1)

| Item | Value |
|---|---|
| Geometry | Straight, L = 8, 4 elements, in the X1–X2 plane from (5.657, 0, 0) to (0, 5.657, 0) |
| Stiffness | EA = 5e5, EI = 4.166e4, GJ = 3.206e4 |
| Inertia | m = 0.1 per length, J2 = J3 = 8.33e-3 per length (see note) |
| Torsional inertia | J1 = J2 + J3 = 1.667e-2 (assumed) |
| Restraints, loads | None (free flight), no gravity |
| Initial translation | v = 0.1 along n = (1, 1, 0)/√2 |
| Initial spin | ω = 0.1π about n, through the mid-point (all nodes) |
| Initial out-of-plane velocity | Linear along the beam: −0.4π at (5.657, 0, 0) to +0.4π at (0, 5.657, 0), along X3 |
| Time integration | Δt = 0.5 and 0.25; HHT α = −0.05 and −0.10; Newmark (β = 0.25, γ = 0.5) as negative test |
| Exact solution | Mid-point moves at v·n; beam rotates rigidly about n at ω (period 20 s); T0 ≈ 0.21 J |

Note: Foti Fig. 4 reads J2 = J3 = 8.33 × 10³. That is inconsistent with the other data
(m·EI/EA = 8.33e-3), so the exponent is taken as −3.

#### D2: right-angle cantilever (Grange §6.4)

| Item | Value |
|---|---|
| Geometry | Leg 1: (0,0,0) to B (10,0,0). Leg 2: B to A (10,10,0). Z is downward in the source |
| Restraints | Fully fixed at the origin, A free (assumed from the source figure) |
| Stiffness | EA = GA = 1e6, EIy = EIz = GJ = 1e3 |
| Inertia | Aρ = 1, Jρ = [20, 10, 10] (torsion, y, z) |
| Load | Force at B along +Z: 0 at t = 0, 50 at t = 1, 0 at t = 2 |
| Mesh, time | 2, 4 and 10 elements per leg; Δt = 0.25; T = 30 |
| Compare | Displacements of B (X, Y, Z) and A (Z), total energy after t = 2 |

The source reports loss of convergence at about t = 45 with Δt = 0.25.

Foti §5.2 is a variant (EA = 5.0e4, EI = 4.166e3, GJ = 3.470e3, m = 0.1, load peak at t = 0.87).
It does not print L or the peak load, so it cannot be reproduced from that paper alone.

#### D3: flexible beam in free flight (Grange §6.2)

| Item | Value |
|---|---|
| Geometry | Straight, length 10, from (6,0,0) to (0,0,8), 10 elements |
| Restraints | None |
| Stiffness | EA = GA = 1000, EIy = EIz = GJ = 500 |
| Inertia | Aρ = 1, Jρ = [20, 10, 10] (torsion, y, z) |
| Loads at node (6,0,0) | M_Y: 0 at t = 0, 200 at t = 2.5, 0 at t = 5. F_X = M_Y/10, M_Z = M_Y/2 |
| Time | Δt = 0.05; T = 15 (source also runs to 500 for energy conservation) |
| Compare | Deformed shapes at the plotted times; energy constant after t = 5 |

The source adds viscous damping (η = 2) to match the dissipation in older published results.
Its undamped path differs slightly, so state which one is compared.

#### D4: Lee's frame, dynamic (Grange §6.5)

| Item | Value |
|---|---|
| Geometry | C (0,0,0) to corner (0,12,0) to D (12,12,0). B and A are the mid-points of legs C and D. Z up |
| Section | 0.3 along Z, 0.2 in plane; A = 0.06; I = 4.5e-4 (out-of-plane bending), 2.0e-4 (in-plane); J = 0.196 × 0.3 × 0.2³ = 4.704e-4 |
| Material | E = 210 GPa, ν = 0.3, ρ = 7850 |
| Restraints | Hinged at C and D: translations fixed, rotations free (assumed; check Le et al. 2014) |
| Loads | Along −Z at B and +Z at A: 0 at t = 0, 3 MN at t = 0.1, 0 at t = 0.2 |
| Mesh, time | 8, 16 and 40 elements in total; Δt = 0.01; T = 0.8 |
| Compare | Displacement of A in X, Y, Z (source Fig. 15) |

With translations only fixed, rigid rotation about line CD is unrestrained.

#### D5: natural frequencies (our own case, dimensions chosen)

| Item | Value |
|---|---|
| Section | 12.75" OD × 17.5 mm wall steel pipe, E = 207 GPa, ν = 0.3, ρ = 7700 |
| Derived | A = 0.016842 m², I = 1.9823e-4 m⁴, m = 129.69 kg/m |
| Geometry | Straight, L = 20 m, 20 and 40 elements |
| Conditions | In air (no added mass), no gravity, no axial force, no damping |

| Bending mode | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Pinned–pinned, Hz | 2.209 | 8.836 | 19.880 | 35.343 | 55.223 |
| Cantilever, Hz | 0.787 | 4.932 | 13.808 | 27.059 | 44.731 |

Euler–Bernoulli values, f = (βL)²/(2πL²)·√(EI/m), with βL = nπ (pinned) or
1.875104, 4.694091, 7.854757, 10.995541, 14.137168 (cantilever). Each occurs twice (two bending planes).
For pinned–pinned, restrain axial rotation at one end. Rotary inertia lowers mode 5 by under 0.5 %.

## Level 4: marine dynamics (M7)

| ID | Case | Reference | Pass criterion |
|---|---|---|---|
| MD1 | Hanging pipe with harmonic top heave, no waves | Linearised cable/beam response; later OrcaFlex | Tension amplitude vs frequency matches |
| MD2 | Dynamic J-lay: de Vries case with PM sea, Hs = 3 m, Tz = 7 s, heading 110° | de Vries (2019) §8.5 (qualitative) | Stick–slip at touchdown and lateral asymmetry reproduced; stable for 180 s at Δt = 0.1 s |

## Level 5 onward (Phases 2–3)

| ID | Case | Reference |
|---|---|---|
| SL1 | Static S-lay overbend with stinger rollers | In-house Abaqus overbend cases (53 Mode A/B cases) and OrcaFlex |
| SL2 | S-lay regular-wave dynamics | OrcaFlex (global tension, curvature envelope, DNV utilisation) |
| SL3 | Shallow and deep S-lay statics with the old and new roller contact | Hop (2024) §6.1 approach: tension and curvature vs arc length vs OrcaFlex |
| RB1 | Rigid wheel gyroscopic moment | Grange (2024) §6.1, analytical |
| ILT1 | ILT passage over the stinger | OrcaFlex |
| PL1 | PLET laydown through splash zone to seabed | OrcaFlex; Han et al., Wu et al. (published PLET cases) |
