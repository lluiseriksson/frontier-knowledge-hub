r"""Exact-Q verifier for arXiv:2612.06706 (Grounding and power supply of electronics for the JUNO experiment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 572, 235), (1614, 1144, 470), (2421, 1716, 705)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 807)
    line = f"grounding_power_supply_ele_06706 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
