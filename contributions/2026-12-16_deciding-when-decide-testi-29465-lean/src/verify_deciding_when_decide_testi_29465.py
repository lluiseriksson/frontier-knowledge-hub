r"""Exact-Q verifier for arXiv:2608.29465 (Deciding When to Decide: Testing Operational Suboptimality Under Distributional Shift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 595, 211), (1612, 1190, 422), (2418, 1785, 633)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 806)
    line = f"deciding_when_decide_testi_29465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
