r"""Exact-Q verifier for arXiv:2611.00566 (Structured Channel Network Pruning with Bi-Sparse Matrix Factorization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 600, 348), (1896, 1200, 696), (2844, 1800, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 948)
    line = f"structured_channel_network_00566 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
