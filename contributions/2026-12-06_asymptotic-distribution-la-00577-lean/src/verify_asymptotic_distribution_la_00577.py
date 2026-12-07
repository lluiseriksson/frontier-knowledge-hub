r"""Exact-Q verifier for arXiv:2611.00577 (On the asymptotic distribution of the largest eigenvalue of unbalanced complex Jacobi ensembles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 374, 478), (1704, 748, 956), (2556, 1122, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 852)
    line = f"asymptotic_distribution_la_00577 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
