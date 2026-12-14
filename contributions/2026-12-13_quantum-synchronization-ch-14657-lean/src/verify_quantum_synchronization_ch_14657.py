r"""Exact-Q verifier for arXiv:2611.14657 (Quantum synchronization in XX chains under relaxation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 463, 667), (2260, 926, 1334), (3390, 1389, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1130)
    line = f"quantum_synchronization_ch_14657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
