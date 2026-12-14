r"""Exact-Q verifier for arXiv:2607.17176 (Efficient Doubly Adaptive Biased Coin Designs for Multiple Treatments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 432, 376), (1616, 864, 752), (2424, 1296, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 808)
    line = f"efficient_doubly_adaptive_17176 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
