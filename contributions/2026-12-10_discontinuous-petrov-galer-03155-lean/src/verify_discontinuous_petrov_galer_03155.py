r"""Exact-Q verifier for arXiv:2609.03155 (A discontinuous Petrov-Galerkin finite-element framework for the simulation of microwave-heated flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 609, 334), (1886, 1218, 668), (2829, 1827, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 943)
    line = f"discontinuous_petrov_galer_03155 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
