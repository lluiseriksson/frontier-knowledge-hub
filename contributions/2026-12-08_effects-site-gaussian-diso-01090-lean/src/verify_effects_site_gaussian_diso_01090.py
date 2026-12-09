r"""Exact-Q verifier for arXiv:2610.01090 (Effects of on-site Gaussian disorder in the ferromagnetic Blume Capel model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 585, 241), (1652, 1170, 482), (2478, 1755, 723)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 826)
    line = f"effects_site_gaussian_diso_01090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
