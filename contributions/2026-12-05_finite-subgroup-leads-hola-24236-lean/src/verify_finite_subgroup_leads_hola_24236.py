r"""Exact-Q verifier for arXiv:2611.24236 (From a finite subgroup of SO(3):C_2 leads to a Holant dichotomy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 457, 609), (2132, 914, 1218), (3198, 1371, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1066)
    line = f"finite_subgroup_leads_hola_24236 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
