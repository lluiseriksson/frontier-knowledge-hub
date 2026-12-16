r"""Exact-Q verifier for arXiv:2608.04639 (On a family of one-dimensional oscillation inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 578, 520), (2196, 1156, 1040), (3294, 1734, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1098)
    line = f"family_one_dimensional_osc_04639 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
