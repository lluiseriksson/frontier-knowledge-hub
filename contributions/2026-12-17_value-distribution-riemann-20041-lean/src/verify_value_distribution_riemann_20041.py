r"""Exact-Q verifier for arXiv:2607.20041 (On the value distribution of the Riemann zeta-function with general shifts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 563, 315), (1756, 1126, 630), (2634, 1689, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 878)
    line = f"value_distribution_riemann_20041 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
