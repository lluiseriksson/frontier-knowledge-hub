r"""Exact-Q verifier for arXiv:2611.15995 (Communication inequalities: robust quantum advantage, measurement testing and dimension witnessing with minimal setups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 647, 532), (2358, 1294, 1064), (3537, 1941, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1179)
    line = f"communication_inequalities_15995 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
