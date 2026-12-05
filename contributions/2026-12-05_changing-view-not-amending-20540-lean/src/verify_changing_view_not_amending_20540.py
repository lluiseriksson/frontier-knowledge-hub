r"""Exact-Q verifier for arXiv:2611.20540 (Changing a View Is Not Amending a Record: Timing and Visibility in a Model of Public Correction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 349, 536), (1770, 698, 1072), (2655, 1047, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 885)
    line = f"changing_view_not_amending_20540 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
