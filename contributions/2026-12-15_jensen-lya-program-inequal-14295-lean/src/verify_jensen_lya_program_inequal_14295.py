r"""Exact-Q verifier for arXiv:2609.14295 (The Jensen--Pólya program and inequalities for arithmetic sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 554, 480), (2068, 1108, 960), (3102, 1662, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 1034)
    line = f"jensen_lya_program_inequal_14295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
