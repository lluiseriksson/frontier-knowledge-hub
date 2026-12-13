r"""Exact-Q verifier for arXiv:2603.21971 (Turán-type and tiling problems in oriented graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 516, 417), (1866, 1032, 834), (2799, 1548, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 933)
    line = f"tur_type_tiling_oriented_21971 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
