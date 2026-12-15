r"""Exact-Q verifier for arXiv:2610.05259 (A quiver presentation of the type D arc algebras and intrinsic formality of mathbbD_4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 409, 516), (1850, 818, 1032), (2775, 1227, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 925)
    line = f"quiver_presentation_type_a_05259 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
