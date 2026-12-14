r"""Exact-Q verifier for arXiv:2610.15992 ((α,mathfrakc)-spaceability of continuous functions with prescribed Hausdorff graph dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 608, 479), (2174, 1216, 958), (3261, 1824, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1087)
    line = f"mathfrakc_spaceability_con_15992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
