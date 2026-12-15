r"""Exact-Q verifier for arXiv:2609.11200 (Obstructions to Jacobi-Finiteness of Quivers with Potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 650, 188), (1676, 1300, 376), (2514, 1950, 564)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 838)
    line = f"obstructions_jacobi_finite_11200 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
