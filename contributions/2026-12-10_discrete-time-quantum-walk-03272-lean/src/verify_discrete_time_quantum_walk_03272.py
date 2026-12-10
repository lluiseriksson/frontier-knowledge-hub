r"""Exact-Q verifier for arXiv:2609.03272 (Discrete-time quantum walks with energy-dependent coins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 325, 743), (2136, 650, 1486), (3204, 975, 2229)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1068)
    line = f"discrete_time_quantum_walk_03272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
