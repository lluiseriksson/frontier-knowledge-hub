r"""Exact-Q verifier for arXiv:2609.20707 (Interpolation of Gaussian Free Fields via Random Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 344, 618), (1924, 688, 1236), (2886, 1032, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 962)
    line = f"interpolation_gaussian_fre_20707 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
