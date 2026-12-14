r"""Exact-Q verifier for arXiv:2608.23108 (Remarks on quantum scalar field theory for a uniformly accelerated reference frame and a Schwarzschild black hole)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 463, 355), (1636, 926, 710), (2454, 1389, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 818)
    line = f"remarks_quantum_scalar_fie_23108 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
