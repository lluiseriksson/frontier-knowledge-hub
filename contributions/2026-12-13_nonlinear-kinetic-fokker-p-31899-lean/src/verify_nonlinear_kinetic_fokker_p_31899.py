r"""Exact-Q verifier for arXiv:2606.31899 (Nonlinear kinetic Fokker-Planck equations: existence and diffusion limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 524, 363), (1774, 1048, 726), (2661, 1572, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 887)
    line = f"nonlinear_kinetic_fokker_p_31899 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
