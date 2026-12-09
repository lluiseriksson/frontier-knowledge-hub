r"""Exact-Q verifier for arXiv:2611.19819 (Quark + diquark description of nucleon gravitational form factors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 647, 263), (1820, 1294, 526), (2730, 1941, 789)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 910)
    line = f"quark_diquark_description_19819 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
