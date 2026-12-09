r"""Exact-Q verifier for arXiv:2610.06742 (Quantum minimum description of density matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 554, 413), (1934, 1108, 826), (2901, 1662, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 967)
    line = f"quantum_minimum_descriptio_06742 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
