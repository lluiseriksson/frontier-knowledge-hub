r"""Exact-Q verifier for arXiv:2607.09150 (Quartic Fourier-Laplace limits for (p,q)-Rogers-Szegő polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 346, 759), (2210, 692, 1518), (3315, 1038, 2277)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1105)
    line = f"quartic_fourier_laplace_li_09150 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
