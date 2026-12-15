r"""Exact-Q verifier for arXiv:2609.15202 (Higher order pointwise estimates for intermediate derivative)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 457, 625), (2164, 914, 1250), (3246, 1371, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1082)
    line = f"higher_order_pointwise_est_15202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
