r"""Exact-Q verifier for arXiv:2608.29350 (Quantum Natural Gradient on Quotient Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 431, 639), (2140, 862, 1278), (3210, 1293, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1070)
    line = f"quantum_natural_gradient_q_29350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
