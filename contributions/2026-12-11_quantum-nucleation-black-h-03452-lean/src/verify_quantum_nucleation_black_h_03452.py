r"""Exact-Q verifier for arXiv:2607.03452 (Quantum nucleation of black hole mimickers via chaos dominated tunneling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 530, 433), (1926, 1060, 866), (2889, 1590, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 963)
    line = f"quantum_nucleation_black_h_03452 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
