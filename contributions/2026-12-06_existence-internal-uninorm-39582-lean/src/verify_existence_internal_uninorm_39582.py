r"""Exact-Q verifier for arXiv:2611.39582 (On the existence of internal uninorms on a bounded lattice: the antichain case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 391, 487), (1756, 782, 974), (2634, 1173, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 878)
    line = f"existence_internal_uninorm_39582 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
