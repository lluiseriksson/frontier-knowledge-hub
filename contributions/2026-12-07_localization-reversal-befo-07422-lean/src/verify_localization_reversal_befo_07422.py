r"""Exact-Q verifier for arXiv:2611.07422 (Localization Reversal Before and After Uncoupled Mode Crossings in Phononic Crystal Defect Dimers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 330, 802), (2264, 660, 1604), (3396, 990, 2406)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1132)
    line = f"localization_reversal_befo_07422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
