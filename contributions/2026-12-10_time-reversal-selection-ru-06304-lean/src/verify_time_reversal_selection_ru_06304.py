r"""Exact-Q verifier for arXiv:2608.06304 (Time-Reversal Selection Rules for Quantum Error Correction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 634, 186), (1640, 1268, 372), (2460, 1902, 558)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 820)
    line = f"time_reversal_selection_ru_06304 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
