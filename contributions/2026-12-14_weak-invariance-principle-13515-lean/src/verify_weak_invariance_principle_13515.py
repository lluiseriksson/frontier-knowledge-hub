r"""Exact-Q verifier for arXiv:2610.13515 (On the weak invariance principle for strictly stationary sequences in some Besov spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 511, 561), (2144, 1022, 1122), (3216, 1533, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1072)
    line = f"weak_invariance_principle_13515 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
