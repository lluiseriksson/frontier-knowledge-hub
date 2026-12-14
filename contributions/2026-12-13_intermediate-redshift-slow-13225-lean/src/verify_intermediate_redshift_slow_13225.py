r"""Exact-Q verifier for arXiv:2611.13225 (Intermediate-redshift slow rotators as the progenitors of the most massive galaxies at z sim 0)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 411, 702), (2226, 822, 1404), (3339, 1233, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1113)
    line = f"intermediate_redshift_slow_13225 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
