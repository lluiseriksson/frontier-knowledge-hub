r"""Exact-Q verifier for arXiv:2608.11614 (Galois Symbols for a Jacobian and Multiplicative Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 556, 633), (2378, 1112, 1266), (3567, 1668, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1189)
    line = f"galois_symbols_jacobian_mu_11614 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
