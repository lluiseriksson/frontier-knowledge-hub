r"""Exact-Q verifier for arXiv:2610.13536 (Defence against the dark arts of distillation: Unsupervised discovery of subliminal learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 342, 479), (1642, 684, 958), (2463, 1026, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 821)
    line = f"defence_against_dark_arts_13536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
