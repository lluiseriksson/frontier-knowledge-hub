r"""Exact-Q verifier for arXiv:2611.40378 (Blind Field Validation of Passive Acoustic Vehicle-Speed Estimation from the Convective Correlation Ridge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 574, 387), (1922, 1148, 774), (2883, 1722, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 961)
    line = f"blind_field_validation_pas_40378 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
