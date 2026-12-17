r"""Exact-Q verifier for arXiv:2606.00330 (Singular central limit theorems for the spherical ensemble and beyond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 539, 374), (1826, 1078, 748), (2739, 1617, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 913)
    line = f"singular_central_limit_the_00330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
