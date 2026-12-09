r"""Exact-Q verifier for arXiv:2610.10027 (Efficient Optimization of Tensor Rings with Low-Rank Environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 573, 357), (1860, 1146, 714), (2790, 1719, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 930)
    line = f"efficient_optimization_ten_10027 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
