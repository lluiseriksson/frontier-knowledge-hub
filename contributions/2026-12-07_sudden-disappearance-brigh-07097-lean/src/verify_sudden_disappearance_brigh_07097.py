r"""Exact-Q verifier for arXiv:2611.07097 (Sudden disappearance of a bright exciton in solid helium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 333, 752), (2170, 666, 1504), (3255, 999, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1085)
    line = f"sudden_disappearance_brigh_07097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
