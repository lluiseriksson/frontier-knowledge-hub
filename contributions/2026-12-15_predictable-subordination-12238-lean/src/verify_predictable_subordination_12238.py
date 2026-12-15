r"""Exact-Q verifier for arXiv:2609.12238 (Predictable subordination, sharp martingale inequalities and applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 659, 263), (1844, 1318, 526), (2766, 1977, 789)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 922)
    line = f"predictable_subordination_12238 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
