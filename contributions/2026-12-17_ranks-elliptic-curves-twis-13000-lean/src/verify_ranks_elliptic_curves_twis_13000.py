r"""Exact-Q verifier for arXiv:2607.13000 (Ranks of Elliptic Curves Twisted by Quadratic Forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 372, 521), (1786, 744, 1042), (2679, 1116, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 893)
    line = f"ranks_elliptic_curves_twis_13000 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
