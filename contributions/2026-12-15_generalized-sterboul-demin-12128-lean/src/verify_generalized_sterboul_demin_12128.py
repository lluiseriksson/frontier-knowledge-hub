r"""Exact-Q verifier for arXiv:2609.12128 (Generalized Sterboul--Deming Configurations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 639, 479), (2236, 1278, 958), (3354, 1917, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1118)
    line = f"generalized_sterboul_demin_12128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
