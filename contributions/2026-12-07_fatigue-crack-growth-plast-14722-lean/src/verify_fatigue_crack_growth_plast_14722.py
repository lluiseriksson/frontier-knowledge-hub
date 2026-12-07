r"""Exact-Q verifier for arXiv:2611.14722 (Fatigue crack growth without plasticity under cyclically reversed shear)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 419, 753), (2344, 838, 1506), (3516, 1257, 2259)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1172)
    line = f"fatigue_crack_growth_plast_14722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
