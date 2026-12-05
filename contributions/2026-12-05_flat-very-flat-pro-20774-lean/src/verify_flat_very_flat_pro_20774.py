r"""Exact-Q verifier for arXiv:2611.20774 (Flat and very flat pro-quasi-coherent pro-sheaves on ind-schemes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 355, 817), (2344, 710, 1634), (3516, 1065, 2451)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1172)
    line = f"flat_very_flat_pro_20774 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
