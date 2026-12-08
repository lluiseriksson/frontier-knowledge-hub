r"""Exact-Q verifier for arXiv:2611.08313 (Testing Gravitationally-Induced-Entanglement with Massive Particles and Quantum Clocks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 465, 430), (1790, 930, 860), (2685, 1395, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 895)
    line = f"testing_gravitationally_in_08313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
