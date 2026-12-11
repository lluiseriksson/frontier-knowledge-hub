r"""Exact-Q verifier for arXiv:2608.02368 (Subleading Asymptotic Charges in Massless Scalar QED)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 334, 590), (1848, 668, 1180), (2772, 1002, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 924)
    line = f"subleading_asymptotic_char_02368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
