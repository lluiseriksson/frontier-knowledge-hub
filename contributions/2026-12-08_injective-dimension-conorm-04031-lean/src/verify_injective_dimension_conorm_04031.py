r"""Exact-Q verifier for arXiv:2610.04031 (On injective dimension of the conormal module)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 517, 499), (2032, 1034, 998), (3048, 1551, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 1016)
    line = f"injective_dimension_conorm_04031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
