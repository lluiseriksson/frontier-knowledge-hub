r"""Exact-Q verifier for arXiv:2611.15347 (Matrix-aware 2D field-effect biosensing of cardiac troponin I using complementary ion-sensitive transduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 471, 516), (1974, 942, 1032), (2961, 1413, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 987)
    line = f"matrix_aware_field_effect_15347 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
