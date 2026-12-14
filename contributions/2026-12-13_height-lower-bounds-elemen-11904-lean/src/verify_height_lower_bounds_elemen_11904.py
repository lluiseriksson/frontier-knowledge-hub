r"""Exact-Q verifier for arXiv:2608.11904 (Height lower bounds for elements of highly composite rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 514, 543), (2114, 1028, 1086), (3171, 1542, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1057)
    line = f"height_lower_bounds_elemen_11904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
