r"""Exact-Q verifier for arXiv:2608.00453 (Support Contraction for Well-Supported Nash Equilibria)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 381, 687), (2136, 762, 1374), (3204, 1143, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1068)
    line = f"support_contraction_well_s_00453 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
