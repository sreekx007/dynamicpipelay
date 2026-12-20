"""Core finite element machinery.

Planned modules (see docs/SOLVER_PLAN.md):
- rotations.py: quaternion/rotation-matrix utilities, exact exponential map, Spurrier extraction (M1)
- element.py:   two-node 3D corotational beam element, internal force and tangent (M2)
- mesh.py:      node/element topology, section and material properties (M3)
- assembly.py:  global DOF numbering, sparse assembly, boundary conditions (M3)
"""
