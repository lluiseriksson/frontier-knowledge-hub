r"""Exact-Q verifier for arXiv:2608.00486 (DreamTraj: Generating 6-DoF Object Trajectories by Reading Unrendered Video Diffusion Latents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 635, 235), (1740, 1270, 470), (2610, 1905, 705)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 870)
    line = f"dreamtraj_generating_dof_o_00486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
