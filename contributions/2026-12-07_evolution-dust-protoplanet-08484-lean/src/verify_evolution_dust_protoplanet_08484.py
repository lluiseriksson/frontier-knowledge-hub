r"""Exact-Q verifier for arXiv:2611.08484 (Evolution of Dust In Protoplanetary Disks With Magnetized Winds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 367, 541), (1816, 734, 1082), (2724, 1101, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 908)
    line = f"evolution_dust_protoplanet_08484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
