# dynamicpipelay

A dynamic 3D corotational beam solver for subsea pipeline installation. Its first targets are
PLET and ILT deployment during S-lay and J-lay. The second aim is to generate validated data for
machine-learning studies on installation parameter optimisation.

> **Status:** initialised (M0). No solver code yet. The basic solver is planned in
> [`docs/SOLVER_PLAN.md`](docs/SOLVER_PLAN.md).

## Approach in one paragraph

The pipe is discretised into two-node corotational beam elements (Crisfield's 3D formulation as
modified by de Vries). Each node has three translations and three rotations, and the nodal triads
are updated multiplicatively. Statics use Newton–Raphson with load stepping. Dynamics use the
implicit HHT-α scheme. Loads are gravity, buoyancy and Morison hydrodynamics, plus penalty
contact with the seabed and stinger rollers. PLETs and ILTs are added later as 6-DOF rigid
bodies. Results are benchmarked first against classical beam problems, then against published
pipelay results, and finally against OrcaFlex.

## Repository layout

```
docs/                 Plans, conventions, decision log, benchmark ladder
  modules/            Living design document per solver module
references/           BibTeX and per-paper notes (PDFs stay local, never committed)
src/dynamicpipelay/   Solver package (placeholders until each milestone starts)
  core/               Rotations, corotational element, mesh, assembly
  solvers/            Static Newton–Raphson, HHT-α dynamics
  loads/              Gravity, buoyancy, Morison, waves and current
  contact/            Seabed and stinger-roller penalty contact
  bodies/             Rigid bodies (PLET/ILT) and vessel kinematics
  io/                 Model input and results file format
  post/               Effective/wall tension, strain, DNV checks
tests/                Unit tests and benchmark cases
viewer/               3D dynamic visualiser (later phase)
ml/                   Batch runner and surrogate/optimisation studies (later phase)
```

## Key documents

| Document | Purpose |
|---|---|
| [`docs/ROADMAP.md`](docs/ROADMAP.md) | Phases from basic solver to ML studies |
| [`docs/SOLVER_PLAN.md`](docs/SOLVER_PLAN.md) | Basic solver development plan (milestones M1–M7) |
| [`docs/BENCHMARKS.md`](docs/BENCHMARKS.md) | Verification and validation ladder with reference values |
| [`docs/CONVENTIONS.md`](docs/CONVENTIONS.md) | Units, axes, sign and rotation conventions |
| [`docs/DECISIONS.md`](docs/DECISIONS.md) | Decision log (agreed / proposed / open) |
| [`references/README.md`](references/README.md) | Reading list and paper notes |

## Getting started (once code exists)

```bash
python -m pip install -e ".[dev]"
pytest
```

## Licence

Not chosen yet. See open decision D-012 in [`docs/DECISIONS.md`](docs/DECISIONS.md).
