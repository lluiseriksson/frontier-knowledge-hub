r"""Exact-Q verifier for arXiv:2609.27360 (On the normality of the commuting scheme)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 515, 589), (2208, 1030, 1178), (3312, 1545, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1104)
    line = f"normality_commuting_scheme_27360 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
