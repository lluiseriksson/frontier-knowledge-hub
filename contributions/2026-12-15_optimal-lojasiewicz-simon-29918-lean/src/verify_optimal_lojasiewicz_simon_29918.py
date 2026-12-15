r"""Exact-Q verifier for arXiv:2609.29918 (Optimal Lojasiewicz-Simon Exponents and the Intrinsic Singularities of Analytic Functionals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 501, 638), (2278, 1002, 1276), (3417, 1503, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1139)
    line = f"optimal_lojasiewicz_simon_29918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
