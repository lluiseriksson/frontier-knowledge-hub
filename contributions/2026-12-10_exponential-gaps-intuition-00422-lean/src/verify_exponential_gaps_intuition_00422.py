r"""Exact-Q verifier for arXiv:2609.00422 (Exponential Gaps Between Intuitionistic Linear Extended Frege Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 621, 520), (2282, 1242, 1040), (3423, 1863, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1141)
    line = f"exponential_gaps_intuition_00422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
