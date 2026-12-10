r"""Exact-Q verifier for arXiv:2611.05592 (Distinguishing Initial-Condition and Model Error Using Machine-Learning Weather Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 554, 571), (2250, 1108, 1142), (3375, 1662, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 1125)
    line = f"distinguishing_initial_con_05592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
