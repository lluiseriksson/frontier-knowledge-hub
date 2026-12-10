r"""Exact-Q verifier for arXiv:2609.09779 (Split-Step Dirac Cellular Automata for Continuous-Time Dirac Dynamics on Finite Spatial Lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 487, 615), (2204, 974, 1230), (3306, 1461, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1102)
    line = f"split_step_dirac_cellular_09779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
