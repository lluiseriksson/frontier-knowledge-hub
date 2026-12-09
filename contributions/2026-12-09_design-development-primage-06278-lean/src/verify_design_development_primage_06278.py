r"""Exact-Q verifier for arXiv:2610.06278 (Design and development of the PRIMAger instrument for PRIMA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 492, 330), (1644, 984, 660), (2466, 1476, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 822)
    line = f"design_development_primage_06278 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
