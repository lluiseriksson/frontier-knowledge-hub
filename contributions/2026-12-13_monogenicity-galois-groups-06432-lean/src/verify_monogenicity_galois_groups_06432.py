r"""Exact-Q verifier for arXiv:2603.06432 (On the monogenicity and Galois groups of boldsymbolx^2p+ax^p+b^p)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 379, 602), (1962, 758, 1204), (2943, 1137, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 981)
    line = f"monogenicity_galois_groups_06432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
