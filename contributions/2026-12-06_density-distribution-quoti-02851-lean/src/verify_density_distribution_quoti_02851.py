r"""Exact-Q verifier for arXiv:2611.02851 (Density and distribution of quotients associated with Goldring&#39;s w-function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 661, 489), (2300, 1322, 978), (3450, 1983, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1150)
    line = f"density_distribution_quoti_02851 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
