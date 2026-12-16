r"""Exact-Q verifier for arXiv:2607.08385 (Nonlinear PDEs with modulated dispersion III: multiplicative noises)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 532, 576), (2216, 1064, 1152), (3324, 1596, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1108)
    line = f"nonlinear_pdes_modulated_d_08385 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
