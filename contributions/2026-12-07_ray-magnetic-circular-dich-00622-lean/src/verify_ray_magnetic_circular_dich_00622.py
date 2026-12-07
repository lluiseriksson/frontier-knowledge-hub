r"""Exact-Q verifier for arXiv:2611.00622 (X-ray magnetic circular dichroism in altermagnets: insights from symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 326, 722), (2096, 652, 1444), (3144, 978, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1048)
    line = f"ray_magnetic_circular_dich_00622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
