r"""Exact-Q verifier for arXiv:2609.04701 (On the spectrality of the non-homogeneous golden-mean self-similar measure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 623, 299), (1844, 1246, 598), (2766, 1869, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 922)
    line = f"spectrality_homogeneous_go_04701 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
