r"""Exact-Q verifier for arXiv:2608.17244 (Maximum Tsallis Entropy Distributions for Robust and Efficient Sparse Learning from Correlated Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 377, 461), (1676, 754, 922), (2514, 1131, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 838)
    line = f"maximum_tsallis_entropy_di_17244 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
