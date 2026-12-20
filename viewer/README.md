# 3D dynamic visualiser (Phase 4)

Planned as two layers that read the same results file (`src/dynamicpipelay/io/results.py`):

1. **PyVista (development):** live or post-run views of the pipe tube coloured by strain or
   tension, nodal triads and contact forces. Exports VTK/PVD for ParaView animation.
2. **Browser viewer (review and ML work):** a three.js page with a time scrubber, a tube coloured
   by strain, rigid PLET/ILT bodies, seabed, stinger and wave surface, plus linked time-history
   plots. No install needed.

The results format will be fixed before the viewer is built, so the viewer can be tested on
analytical cases (catenary, regular-wave response) before the dynamic solver exists.
