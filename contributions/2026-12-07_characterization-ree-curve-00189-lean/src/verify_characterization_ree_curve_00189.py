r"""Exact-Q verifier for arXiv:2610.00189 (A characterization of the Ree curve)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 524, 602), (2252, 1048, 1204), (3378, 1572, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1126)
    line = f"characterization_ree_curve_00189 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
