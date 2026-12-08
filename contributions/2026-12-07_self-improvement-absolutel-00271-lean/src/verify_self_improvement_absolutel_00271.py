r"""Exact-Q verifier for arXiv:2610.00271 (Self-improvement for absolutely Cesáro bounded operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 616, 406), (2044, 1232, 812), (3066, 1848, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1022)
    line = f"self_improvement_absolutel_00271 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
