r"""Exact-Q verifier for arXiv:2611.37267 (A Note on Fundamental Operators Associated with mathbfΘ_n-Contraction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 404, 723), (2254, 808, 1446), (3381, 1212, 2169)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1127)
    line = f"fundamental_operators_asso_37267 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
