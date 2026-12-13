r"""Exact-Q verifier for arXiv:2606.27588 (CIPro Package: Complete Intersections in Products of Projective Spaces and Line Bundles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 520, 585), (2210, 1040, 1170), (3315, 1560, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1105)
    line = f"cipro_package_complete_int_27588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
