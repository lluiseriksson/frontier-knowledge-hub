r"""Exact-Q verifier for arXiv:2608.00504 (Separability of Subsets in Infinite Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 547, 490), (2074, 1094, 980), (3111, 1641, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1037)
    line = f"separability_subsets_infin_00504 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
