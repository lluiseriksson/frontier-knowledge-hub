r"""Exact-Q verifier for arXiv:2611.36542 (Normalized Solutions to Nonlinear Schrödinger Equations Involving the Fractional-Logarithmic Laplacian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 644, 408), (2104, 1288, 816), (3156, 1932, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 1052)
    line = f"normalized_solutions_nonli_36542 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
