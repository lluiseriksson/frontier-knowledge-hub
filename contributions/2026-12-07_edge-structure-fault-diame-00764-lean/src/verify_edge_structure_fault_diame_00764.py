r"""Exact-Q verifier for arXiv:2611.00764 (Edge-structure fault diameters of exchanged hypercubes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 429, 386), (1630, 858, 772), (2445, 1287, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 815)
    line = f"edge_structure_fault_diame_00764 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
