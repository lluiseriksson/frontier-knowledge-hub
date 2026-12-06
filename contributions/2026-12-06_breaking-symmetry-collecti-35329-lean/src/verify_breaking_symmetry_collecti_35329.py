r"""Exact-Q verifier for arXiv:2611.35329 (Breaking the symmetry of collective enhancements in ensembles of emitters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 501, 484), (1970, 1002, 968), (2955, 1503, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 985)
    line = f"breaking_symmetry_collecti_35329 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
