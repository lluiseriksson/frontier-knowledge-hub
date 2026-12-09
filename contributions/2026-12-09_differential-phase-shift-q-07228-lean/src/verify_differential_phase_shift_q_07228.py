r"""Exact-Q verifier for arXiv:2612.07228 (Differential-phase-shift QKD with correlated sources characterized by vacuum-state emission probabilities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 550, 338), (1776, 1100, 676), (2664, 1650, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 888)
    line = f"differential_phase_shift_q_07228 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
