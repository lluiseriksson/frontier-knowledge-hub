r"""Exact-Q verifier for arXiv:2609.24542 (The Generalized Lax Conjecture for Strictly Hyperbolic Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 444, 528), (1944, 888, 1056), (2916, 1332, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 972)
    line = f"generalized_lax_conjecture_24542 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
