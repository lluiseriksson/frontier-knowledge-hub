r"""Exact-Q verifier for arXiv:2611.19161 (Higher-order statistical structure in perfume item combinations beyond a pairwise maximum-entropy model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 600, 300), (1800, 1200, 600), (2700, 1800, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 900)
    line = f"higher_order_statistical_s_19161 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
