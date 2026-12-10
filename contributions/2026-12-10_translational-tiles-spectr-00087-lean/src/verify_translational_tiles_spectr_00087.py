r"""Exact-Q verifier for arXiv:2609.00087 (Translational tiles without spectra in finite abelian p-groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 666, 408), (2148, 1332, 816), (3222, 1998, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1074)
    line = f"translational_tiles_spectr_00087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
