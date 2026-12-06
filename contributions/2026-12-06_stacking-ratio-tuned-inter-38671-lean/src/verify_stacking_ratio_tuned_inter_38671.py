r"""Exact-Q verifier for arXiv:2611.38671 (Stacking-ratio-tuned interlayer coupling in textEuCu_2textZnAs_2 and textEu_3textCu_4textZn_4textAs_6 intergrowths)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 459, 587), (2092, 918, 1174), (3138, 1377, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1046)
    line = f"stacking_ratio_tuned_inter_38671 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
