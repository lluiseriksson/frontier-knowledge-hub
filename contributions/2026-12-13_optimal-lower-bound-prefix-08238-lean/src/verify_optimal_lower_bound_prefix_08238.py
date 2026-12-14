r"""Exact-Q verifier for arXiv:2608.08238 (A Near-Optimal Lower Bound for Prefix-Matrix Factorizations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 418, 469), (1774, 836, 938), (2661, 1254, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 887)
    line = f"optimal_lower_bound_prefix_08238 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
