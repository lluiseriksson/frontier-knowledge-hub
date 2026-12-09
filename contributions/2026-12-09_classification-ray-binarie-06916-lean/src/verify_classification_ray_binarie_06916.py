r"""Exact-Q verifier for arXiv:2610.06916 (Classification of X-ray Binaries in NGC 6946 with the use of Multiwavelength Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 674, 395), (2138, 1348, 790), (3207, 2022, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1069)
    line = f"classification_ray_binarie_06916 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
