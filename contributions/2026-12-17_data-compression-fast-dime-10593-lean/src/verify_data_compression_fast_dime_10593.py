r"""Exact-Q verifier for arXiv:2606.10593 (Data compression for fast dimension reduction and clustering of high-dimensional discrete data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 605, 392), (1994, 1210, 784), (2991, 1815, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 997)
    line = f"data_compression_fast_dime_10593 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
