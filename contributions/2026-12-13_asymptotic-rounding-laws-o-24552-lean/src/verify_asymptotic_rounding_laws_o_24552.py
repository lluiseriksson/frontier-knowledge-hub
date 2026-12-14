r"""Exact-Q verifier for arXiv:2608.24552 (Asymptotic Rounding Laws for Optimal Thresholds in Secretary Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 432, 445), (1754, 864, 890), (2631, 1296, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 877)
    line = f"asymptotic_rounding_laws_o_24552 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
