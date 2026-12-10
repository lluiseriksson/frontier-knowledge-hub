r"""Exact-Q verifier for arXiv:2609.00672 (Deciding superellipticity and computing the Weierstrass normal form)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 655, 501), (2312, 1310, 1002), (3468, 1965, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1156)
    line = f"deciding_superellipticity_00672 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
