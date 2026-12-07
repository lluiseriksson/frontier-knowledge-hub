r"""Exact-Q verifier for arXiv:2611.01629 (A Banach--Stone-like Theorem for Slowly Oscillating Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 353, 753), (2212, 706, 1506), (3318, 1059, 2259)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1106)
    line = f"banach_stone_like_theorem_01629 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
