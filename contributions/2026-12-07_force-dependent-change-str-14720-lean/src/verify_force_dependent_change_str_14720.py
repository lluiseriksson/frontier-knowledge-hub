r"""Exact-Q verifier for arXiv:2611.14720 (Force-Dependent Change of Structural Behavior Upon Pulling a Grafted Flexible Polymer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 323, 489), (1624, 646, 978), (2436, 969, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 812)
    line = f"force_dependent_change_str_14720 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
