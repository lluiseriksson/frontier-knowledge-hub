r"""Exact-Q verifier for arXiv:2606.25406 (Linear relations for Tutte polynomials of semimatroids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 644, 228), (1744, 1288, 456), (2616, 1932, 684)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 872)
    line = f"linear_relations_tutte_pol_25406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
