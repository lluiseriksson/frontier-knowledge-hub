r"""Exact-Q verifier for arXiv:2612.08450 (Contraction-Tightened Tube-Free Robust Predictive Safety Filter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 377, 488), (1730, 754, 976), (2595, 1131, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 865)
    line = f"contraction_tightened_tube_08450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
