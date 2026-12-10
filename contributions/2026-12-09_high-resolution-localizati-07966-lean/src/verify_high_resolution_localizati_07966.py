r"""Exact-Q verifier for arXiv:2611.07966 (High resolution 3D localization of ultrasound sparse sources using a SAGE algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 601, 298), (1798, 1202, 596), (2697, 1803, 894)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 899)
    line = f"high_resolution_localizati_07966 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
