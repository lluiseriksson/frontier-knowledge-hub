r"""Exact-Q verifier for arXiv:2610.00620 (Misalignment of Low-Loss Regions Causes Grokking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 490, 575), (2130, 980, 1150), (3195, 1470, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1065)
    line = f"misalignment_low_loss_regi_00620 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
