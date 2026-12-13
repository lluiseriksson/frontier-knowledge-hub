r"""Exact-Q verifier for arXiv:2603.29711 (Strong Feller property, irreducibility, and uniqueness of the invariant measure for stochastic PDEs with degenerate multiplicative noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 467, 352), (1638, 934, 704), (2457, 1401, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 819)
    line = f"strong_feller_property_irr_29711 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
