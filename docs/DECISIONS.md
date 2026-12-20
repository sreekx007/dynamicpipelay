# Decision log

Statuses: **Agreed** (confirmed by the project owner) · **Proposed** (recommended, awaiting
confirmation) · **Open** (options listed, needs a choice before the milestone named).

| ID | Decision | Status | Date | Notes |
|---|---|---|---|---|
| D-001 | Element: two-node 3D corotational beam (Crisfield 1990/1997) | Agreed | 2026-12-20 | Builds on the user's CR-TL `nlfea` work; torsion included |
| D-002 | Validation against OrcaFlex (Python API) after classical and published benchmarks | Agreed | 2026-12-20 | OrcaFlex lines are lumped-mass with springs, not FE beams, so compare global quantities |
| D-003 | Solver core as agreed: implicit time integration, 6-DOF rigid bodies for structures, Morison loads, penalty contact | Agreed | 2026-12-20 | |
| D-004 | Nodal orientations stored as unit quaternions. Exact exponential map for increments. Spurrier for matrix→quaternion | Proposed | 2026-12-21 | Foti 2014: first-order updates drift and fail. Grange 2024: quaternions avoid singularities |
| D-005 | Force rotation uses de Vries' R = blockdiag(E, T, E, U) in place of Bᵀ, with its simpler K_geo | Proposed | 2026-12-21 | Moments continuous at nodes. Used by Hop (2024) against OrcaFlex. Keep a Crisfield-Bᵀ variant for cross-checking |
| D-006 | Time integration: HHT-α, standard sign, default α_HHT = −0.05 | Proposed | 2026-12-21 | Plain Newmark unstable for rotations (Foti 2014) |
| D-007 | Rotational dynamics on SO(3) | **Open (before M6)** | | A: spatial angular velocity/acceleration with Newmark on the incremental rotation vector (Simo & Vu-Quoc 1988 style). B: rotation vector in T_I SO(3), with all mapping inside the element (Foti 2014). C: full quaternion element (Grange 2024). Recommendation: A for Phase 1 |
| D-008 | Mass: lumped translational mass + lumped rotary inertia ρJ per node (rotated with the nodal triad) | Proposed | 2026-12-21 | Hop's lumped mass has no rotary terms, but torsion and structure roll need them. Consistent inertia later if needed |
| D-009 | Buoyancy: effective-weight (Archimedes) approach first, wall tension in post-processing. Pressure-integrated buoyancy (Yazdchi + de Vries corrections) as a later option | Proposed | 2026-12-21 | Matches OrcaFlex reporting, which makes benchmarking simpler |
| D-010 | Contact: penalty method. Seabed normal + regularised Coulomb (M5). Stinger rollers at arbitrary points on the element (Hop 2024), in Phase 2 | Proposed | 2026-12-21 | Needed so ILTs/PLETs can pass over the stinger |
| D-011 | Language: Python ≥ 3.11 with NumPy and SciPy sparse. Optimise hot loops (Numba or C) only after profiling | Proposed | 2026-12-21 | Matches the existing toolchain |
| D-012 | Licence | **Open (before first public release)** | | Options: MIT, BSD-3, Apache-2.0, GPL-3.0, or keep all rights reserved |
| D-013 | Reference PDFs are not committed. BibTeX and paraphrased notes only | Agreed (by repo visibility) | 2026-12-21 | Repo is public; the Hop thesis is marked confidential |
| D-014 | Results file format | **Open (before Phase 4)** | | Candidates: NPZ + JSON metadata (no extra dependency), or HDF5 (h5py). Decide before the viewer is built |
