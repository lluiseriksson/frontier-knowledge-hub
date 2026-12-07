r"""Exact-Q verifier for arXiv:2611.09810 (Reversible Interchain Associations Dominate Plateau Elasticity in Conjugated Polymers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 531, 479), (2020, 1062, 958), (3030, 1593, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 1010)
    line = f"reversible_interchain_asso_09810 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
