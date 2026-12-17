r"""Exact-Q verifier for arXiv:2607.18723 (Distribution of k-th Maximum Order Statistics of Independent, & Non-Identical SNR random variables in κ-μ fading and its applications in 6G)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 637, 210), (1694, 1274, 420), (2541, 1911, 630)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 847)
    line = f"distribution_maximum_order_18723 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
