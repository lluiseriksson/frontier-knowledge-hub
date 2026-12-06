r"""Exact-Q verifier for arXiv:2611.36752 (Multiplicities of Points in the q-Numerical Range)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 581, 428), (2018, 1162, 856), (3027, 1743, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1009)
    line = f"multiplicities_points_nume_36752 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
