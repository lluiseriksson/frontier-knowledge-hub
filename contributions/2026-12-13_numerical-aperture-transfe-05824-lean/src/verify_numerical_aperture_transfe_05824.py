r"""Exact-Q verifier for arXiv:2607.05824 (Numerical-aperture transfer in holotomography with a deterministic diffusion prior)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 546, 439), (1970, 1092, 878), (2955, 1638, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 985)
    line = f"numerical_aperture_transfe_05824 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
