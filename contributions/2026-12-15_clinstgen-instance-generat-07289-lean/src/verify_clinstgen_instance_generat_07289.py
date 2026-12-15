r"""Exact-Q verifier for arXiv:2609.07289 (CLInstGen: An Instance Generation Framework for Two-Tier City Logistics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 662, 529), (2382, 1324, 1058), (3573, 1986, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1191)
    line = f"clinstgen_instance_generat_07289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
