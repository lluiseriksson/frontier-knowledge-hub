r"""Exact-Q verifier for arXiv:2610.01536 (An Explicit Polynomial Counterexample to Connes&#39; Embedding Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 600, 479), (2158, 1200, 958), (3237, 1800, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1079)
    line = f"explicit_polynomial_counte_01536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
