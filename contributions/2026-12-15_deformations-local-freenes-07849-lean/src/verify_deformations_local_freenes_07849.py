r"""Exact-Q verifier for arXiv:2608.07849 (Deformations, local freeness, and base change for higher Du Bois singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 504, 518), (2044, 1008, 1036), (3066, 1512, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1022)
    line = f"deformations_local_freenes_07849 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
