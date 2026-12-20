# Working notes for this repository

These are standing rules for anyone (human or AI assistant) working in this repo.

## What this project is

A dynamic 3D corotational beam solver for subsea pipelay and PLET/ILT installation, benchmarked
against OrcaFlex and later used to generate data for ML parameter-optimisation studies.
Start with `docs/SOLVER_PLAN.md` and `docs/DECISIONS.md`.

## Workflow per module

1. **Algorithm**: write the equations and the algorithm in `docs/modules/<module>.md` first.
2. **Diagram**: add a data-flow or kinematics sketch to the same document.
3. **Code**: implement in `src/dynamicpipelay/...`.
4. **Test**: unit tests and the relevant benchmark from `docs/BENCHMARKS.md` must pass before
   the module counts as done.

Module documents are living documents. Update them whenever the code changes behaviour.

## Rules

- Every element, load or contact routine that returns a tangent matrix must have a
  finite-difference tangent check in `tests/`.
- Every benchmark result is stamped with the commit hash, inputs and solver settings it came from.
- State the method used whenever reporting an analysis result.
- Engineering evaluations of ILT/S-lay behaviour are deductions from typical behaviour. Word them
  as "based on typical behaviour..." or "my assessment suggests...".
- SI units everywhere in code. Convert only at input/output boundaries.
- Reference PDFs are **never committed** (public repository, publisher copyright). Keep them in
  `references/pdf/`, which is git-ignored. Notes in `references/notes/` are paraphrased
  summaries, not copied text.
- Record any change to an agreed approach in `docs/DECISIONS.md` before changing the code.
