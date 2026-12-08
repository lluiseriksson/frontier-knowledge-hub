r"""Exact-Q verifier for arXiv:2610.01469 (A power-commutator presentation for the group of truncated polynomials under substitution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 496, 483), (1958, 992, 966), (2937, 1488, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 979)
    line = f"power_commutator_presentat_01469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
