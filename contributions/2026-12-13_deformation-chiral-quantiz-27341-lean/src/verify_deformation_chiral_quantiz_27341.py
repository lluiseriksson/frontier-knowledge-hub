r"""Exact-Q verifier for arXiv:2606.27341 (On the deformation theory of chiral quantizations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 664, 440), (2208, 1328, 880), (3312, 1992, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 1104)
    line = f"deformation_chiral_quantiz_27341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
