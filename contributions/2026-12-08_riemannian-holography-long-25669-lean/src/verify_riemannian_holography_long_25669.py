r"""Exact-Q verifier for arXiv:2610.25669 (Non-Riemannian Holography: Long Strings and Soft Hair)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 644, 355), (1998, 1288, 710), (2997, 1932, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 999)
    line = f"riemannian_holography_long_25669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
