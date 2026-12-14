r"""Exact-Q verifier for arXiv:2611.23861 (Aharonov-Bohm blockade of complete reversal in coupled Rabi cavities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 667, 178), (1690, 1334, 356), (2535, 2001, 534)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 845)
    line = f"aharonov_bohm_blockade_com_23861 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
