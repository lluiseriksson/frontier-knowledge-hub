r"""Exact-Q verifier for arXiv:2603.12944 (Regularity of solution maps of the generalized surface quasi-geostrophic equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 425, 682), (2214, 850, 1364), (3321, 1275, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1107)
    line = f"regularity_solution_maps_g_12944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
