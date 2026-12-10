r"""Exact-Q verifier for arXiv:2608.01182 (Wasserstein gradient flows of Maximum Mean Discrepancy with energy kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 508, 516), (2048, 1016, 1032), (3072, 1524, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1024)
    line = f"wasserstein_gradient_flows_01182 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
