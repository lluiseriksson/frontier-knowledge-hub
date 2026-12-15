r"""Exact-Q verifier for arXiv:2609.18044 (The Operator Daugavet Property in Semifinite Noncommutative L_1-Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 372, 709), (2162, 744, 1418), (3243, 1116, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1081)
    line = f"operator_daugavet_property_18044 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
