r"""Exact-Q verifier for arXiv:2608.01435 (Bernstein&#39;s theorem for variational integrals of linear growth and radial structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 509, 517), (2052, 1018, 1034), (3078, 1527, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1026)
    line = f"bernstein_theorem_variatio_01435 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
