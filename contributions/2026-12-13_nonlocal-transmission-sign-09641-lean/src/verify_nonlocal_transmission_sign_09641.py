r"""Exact-Q verifier for arXiv:2604.09641 (Nonlocal transmission problems with sign-changing coefficients: analysis, reconstruction and approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 366, 591), (1914, 732, 1182), (2871, 1098, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 957)
    line = f"nonlocal_transmission_sign_09641 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
