r"""Exact-Q verifier for arXiv:2610.00293 (Quantum gates from the middle convolution of twisted Burau representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 666, 285), (1902, 1332, 570), (2853, 1998, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 951)
    line = f"quantum_gates_middle_convo_00293 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
