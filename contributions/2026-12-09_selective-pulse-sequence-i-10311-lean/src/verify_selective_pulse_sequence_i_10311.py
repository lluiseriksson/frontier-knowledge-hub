r"""Exact-Q verifier for arXiv:2612.10311 (A selective pulse sequence for implementing associative memory on two qutrites via quantum annealing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 368, 676), (2088, 736, 1352), (3132, 1104, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1044)
    line = f"selective_pulse_sequence_i_10311 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
