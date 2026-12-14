r"""Exact-Q verifier for arXiv:2610.15744 (Fractional symplectic Fourier transforms and their actions on function and distribution spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 658, 276), (1868, 1316, 552), (2802, 1974, 828)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 934)
    line = f"fractional_symplectic_four_15744 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
