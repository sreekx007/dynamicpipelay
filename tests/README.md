# Tests

- `unit/`: fast tests per module (rotation identities, element internal forces, finite-difference
  tangent checks, load vectors).
- `benchmarks/`: verification and validation cases from [`docs/BENCHMARKS.md`](../docs/BENCHMARKS.md),
  marked with `@pytest.mark.benchmark`. Run them with `pytest -m benchmark`.

Every routine that returns a tangent matrix gets a finite-difference check: perturb each DOF by
±h, difference the residual, and compare with the analytical tangent (relative error < 1e-6
with central differences).
