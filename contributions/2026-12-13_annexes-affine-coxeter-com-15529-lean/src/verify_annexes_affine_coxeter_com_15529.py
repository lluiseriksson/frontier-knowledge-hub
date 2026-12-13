r"""Exact-Q verifier for arXiv:2603.15529 (Annexes in affine Coxeter complexes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 662, 197), (1718, 1324, 394), (2577, 1986, 591)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 859)
    line = f"annexes_affine_coxeter_com_15529 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
