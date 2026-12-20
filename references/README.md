# References

The bibliography is in [`references.bib`](references.bib). The notes in [`notes/`](notes/) are
paraphrased summaries of what each source contributes to this solver, with equation numbers so
the original can be checked. They are not substitutes for the papers.

**PDFs are not committed.** This repository is public. Keep local copies in `references/pdf/`,
which is git-ignored, named by BibTeX key (e.g. `references/pdf/deVries2019.pdf`).

## Core set (provided at project start)

| Key | Source | Role in this project | Notes |
|---|---|---|---|
| `deVries2019` | de Vries et al. (2019), IJCMESM | **Primary template.** 3D corotational pipelay model: element, distributed loads with load stiffness, buoyancy, Morison, RAO vessel motion, seabed penalty contact, HHT-α. Validated statics against Offpipe | [notes](notes/deVries2019.md) |
| `Hop2024` | Hop (2024), MSc thesis, UT/Allseas | Extends de Vries: Crisfield element with de Vries' force rotation, roller contact at arbitrary points (needed for structure passage), staged static initialisation, OrcaFlex static and dynamic comparison | [notes](notes/Hop2024.md) |
| `Foti2014` | Foti, Martinelli & Perotti (2014) | Dynamics of corotational beams: rotation-update accuracy (exact vs first/second order), inertia from global kinematics, HHT-α needed for stability, dynamic benchmarks | [notes](notes/Foti2014.md) |
| `Grange2024dyn` | Grange & Bertrand (2024), IJSS | Quaternion corotational beam dynamics: mass, Coriolis/centrifugal terms, approximate dynamic tangent, seven dynamic benchmarks with energy checks | [notes](notes/Grange2024.md) |

## Reading order for the basic solver

1. `deVries2019` §2–§3: the element and distributed loads (milestones M2, M4).
2. `Hop2024` Ch. 4: implementation detail, initialisation procedure and algorithms (M2–M5).
3. `Foti2014` §2–§4: rotation kinematics and inertia (M1, M6).
4. `Grange2024dyn` §2–§5: quaternion kinematics and dynamic tangent (M1, M6, benchmarks).
5. `Crisfield1997` Ch. 17 (Vol. 2): full derivation of B and K_geo, when the summaries are not enough.

## To obtain later

- de Vries (2020) PhD thesis: full derivations behind the modified rotation matrix and plasticity.
- Yazdchi & Crisfield (2002): pressure-integrated buoyancy (Phase 2 option).
- Le, Battini & Hjiaj (2014): consistent corotational dynamics (alternative inertia formulation).
- Han et al. and Wu et al.: coupled PLET installation during S-lay, OrcaFlex-validated (Phase 3).
