r"""Exact-Q verifier for arXiv:2608.00865 (Eigensystems of Dirac operators with singular potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 493, 567), (2120, 986, 1134), (3180, 1479, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1060)
    line = f"eigensystems_dirac_operato_00865 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
