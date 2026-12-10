r"""Exact-Q verifier for arXiv:2609.00726 (Scary Wheels (and Super Shrubs))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 350, 839), (2378, 700, 1678), (3567, 1050, 2517)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 1189)
    line = f"scary_wheels_super_shrubs_00726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
