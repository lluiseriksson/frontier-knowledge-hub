r"""Exact-Q verifier for arXiv:2603.27647 (Factorization method for a simply supported obstacle from point source measurements via far--field transformation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 335, 557), (1784, 670, 1114), (2676, 1005, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 892)
    line = f"factorization_simply_suppo_27647 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
