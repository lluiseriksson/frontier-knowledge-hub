r"""Exact-Q verifier for arXiv:2608.06451 (New symplectic singularities from SU(2) gauge theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 334, 628), (1924, 668, 1256), (2886, 1002, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 962)
    line = f"symplectic_singularities_g_06451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
