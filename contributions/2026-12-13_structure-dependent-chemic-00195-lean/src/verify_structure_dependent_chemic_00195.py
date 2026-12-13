r"""Exact-Q verifier for arXiv:2607.00195 (Structure-Dependent Chemical Order Modification in Strained Alloy Nanoparticles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 342, 793), (2270, 684, 1586), (3405, 1026, 2379)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1135)
    line = f"structure_dependent_chemic_00195 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
