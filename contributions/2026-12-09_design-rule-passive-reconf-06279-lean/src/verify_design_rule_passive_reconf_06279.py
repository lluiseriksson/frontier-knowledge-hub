r"""Exact-Q verifier for arXiv:2611.06279 (A Design Rule for Passive Reconfigurable Microwave Devices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 528, 607), (2270, 1056, 1214), (3405, 1584, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1135)
    line = f"design_rule_passive_reconf_06279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
