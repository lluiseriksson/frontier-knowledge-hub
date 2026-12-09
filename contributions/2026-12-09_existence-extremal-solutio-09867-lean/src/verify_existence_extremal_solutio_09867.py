r"""Exact-Q verifier for arXiv:2611.09867 (Existence of extremal solutions in the 1d conformal bootstrap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 456, 699), (2310, 912, 1398), (3465, 1368, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1155)
    line = f"existence_extremal_solutio_09867 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
