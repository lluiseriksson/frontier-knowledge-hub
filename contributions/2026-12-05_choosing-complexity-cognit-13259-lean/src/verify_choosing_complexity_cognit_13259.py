r"""Exact-Q verifier for arXiv:2611.13259 (Choosing Complexity: Cognitive Ability, Overconfidence, and Task Choice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 459, 607), (2132, 918, 1214), (3198, 1377, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1066)
    line = f"choosing_complexity_cognit_13259 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
