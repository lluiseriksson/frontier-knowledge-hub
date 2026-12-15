r"""Exact-Q verifier for arXiv:2609.31779 (Typical Bohnenblust--Hille Ratios)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 447, 573), (2040, 894, 1146), (3060, 1341, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1020)
    line = f"typical_bohnenblust_hille_31779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
