# Batch runs and ML studies (Phase 5)

Starts only after the solver is validated against OrcaFlex for PLET/ILT cases (Phase 3).
Otherwise the surrogate learns solver errors.

Planned contents:

- Design-of-experiments sampling (Latin hypercube / Sobol) over installation parameters
  (lay tension, stinger radius, structure mass and CoG, buoyancy, Hs/Tp/heading, hydro coefficients).
- Batch runner with provenance-stamped outputs (inputs, solver settings, commit hash).
- Surrogates: Gaussian processes with Bayesian optimisation first (200–500 runs), neural
  networks for full time histories later.
- Outputs: peak strain, DNV utilisation, structure roll, minimum tension, landing angle.
