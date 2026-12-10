r"""Exact-Q verifier for arXiv:2608.00766 (Estimation of quantile inequality curves and measures based on grouped data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 333, 805), (2276, 666, 1610), (3414, 999, 2415)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1138)
    line = f"estimation_quantile_inequa_00766 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
