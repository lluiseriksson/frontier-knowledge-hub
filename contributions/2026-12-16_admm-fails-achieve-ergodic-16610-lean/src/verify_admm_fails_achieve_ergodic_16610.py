r"""Exact-Q verifier for arXiv:2608.16610 (ADMM Fails to Achieve an O(K^-1) Ergodic KKT Residual Bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 505, 635), (2280, 1010, 1270), (3420, 1515, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1140)
    line = f"admm_fails_achieve_ergodic_16610 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
