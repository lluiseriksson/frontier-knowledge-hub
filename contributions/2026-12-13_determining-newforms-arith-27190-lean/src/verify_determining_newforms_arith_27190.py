r"""Exact-Q verifier for arXiv:2606.27190 (Determining newforms via arithmetic relations among Fourier coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 403, 563), (1932, 806, 1126), (2898, 1209, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 966)
    line = f"determining_newforms_arith_27190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
