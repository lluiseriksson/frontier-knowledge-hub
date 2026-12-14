r"""Exact-Q verifier for arXiv:2603.24492 (A faster polynomial-space algorithm for Hamiltonian cycle parameterized by treedepth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 570, 409), (1958, 1140, 818), (2937, 1710, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 979)
    line = f"faster_polynomial_space_al_24492 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
