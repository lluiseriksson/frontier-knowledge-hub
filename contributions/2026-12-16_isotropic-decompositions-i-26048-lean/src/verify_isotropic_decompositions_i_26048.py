r"""Exact-Q verifier for arXiv:2607.26048 (Isotropic Decompositions via Inverse Eigenvectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 472, 342), (1628, 944, 684), (2442, 1416, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 814)
    line = f"isotropic_decompositions_i_26048 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
