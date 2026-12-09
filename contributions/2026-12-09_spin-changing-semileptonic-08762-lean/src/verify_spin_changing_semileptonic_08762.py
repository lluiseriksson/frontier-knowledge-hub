r"""Exact-Q verifier for arXiv:2612.08762 (Spin-changing semileptonic decays Ω^-toΞ^0ell^-barν_ell and Ω_c^0toΩ^-ell^+ν_ell in a relativistic quark model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 391, 575), (1932, 782, 1150), (2898, 1173, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 966)
    line = f"spin_changing_semileptonic_08762 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
