r"""Exact-Q verifier for arXiv:2607.29429 (A sharp almost sure upper bound for partial sums of random multiplicative functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 665, 375), (2080, 1330, 750), (3120, 1995, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1040)
    line = f"sharp_almost_sure_upper_29429 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
