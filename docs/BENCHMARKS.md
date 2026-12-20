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
| D2 | Right-angle cantilever, out-of-plane triangular load at the elbow, then free vibration | Simo & Vu-Quoc (1988); Foti (2014) §5.2; Grange (2024) §6.4 | Elbow and tip out-of-plane histories match published curves during forced phase |
| D3 | Flexible "flying spaghetti" beam: EA = GA = 1000, EI = GJ = 500, Aρ = 1, Jρ = [20, 10, 10], 10 el., Δt = 0.05 s, T = 15 s | Simo & Vu-Quoc (1988); Grange (2024) §6.2 | Deformed shapes match. Energy conserved after load removal (no damping) |
| D4 | Lee's frame dynamic: L = 12 m, 0.3 × 0.2 m section, E = 210 GPa, ρ = 7850, 3 MN triangular pulse 0.2 s, Δt = 0.01 s | Le et al. (2014); Grange (2024) §6.5 | Point A histories match with 8–16 elements |
| D5 | Modal check: straight cantilever and pinned–pinned pipe, small amplitude | Analytical beam frequencies | First 5 frequencies within 1 % (refined mesh) |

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
