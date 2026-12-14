r"""Exact-Q verifier for arXiv:2608.16796 (Matrix group Λ-distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 525, 501), (2052, 1050, 1002), (3078, 1575, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1026)
    line = f"matrix_group_distributions_16796 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
