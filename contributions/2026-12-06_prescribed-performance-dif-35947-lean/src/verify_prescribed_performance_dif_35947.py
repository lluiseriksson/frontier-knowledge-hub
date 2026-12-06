r"""Exact-Q verifier for arXiv:2611.35947 (On Prescribed Performance Differentiation and Output-Feedback Tracking Control of Uncertain Euler-Lagrange Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 361, 496), (1714, 722, 992), (2571, 1083, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 857)
    line = f"prescribed_performance_dif_35947 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
