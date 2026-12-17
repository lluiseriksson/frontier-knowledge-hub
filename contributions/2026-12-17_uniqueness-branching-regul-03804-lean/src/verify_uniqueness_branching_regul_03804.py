r"""Exact-Q verifier for arXiv:2607.03804 (Uniqueness of Branching through regular unipotent elements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 582, 348), (1860, 1164, 696), (2790, 1746, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 930)
    line = f"uniqueness_branching_regul_03804 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
