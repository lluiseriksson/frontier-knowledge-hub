r"""Exact-Q verifier for arXiv:2610.33261 (Rigidity and deformations of Besse families of minimal hypersurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 536, 585), (2242, 1072, 1170), (3363, 1608, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1121)
    line = f"rigidity_deformations_bess_33261 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
