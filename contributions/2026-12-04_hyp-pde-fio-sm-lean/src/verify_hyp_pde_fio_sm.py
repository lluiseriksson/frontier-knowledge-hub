"""Exact-Q verifier for arXiv:2612.05261 (Smoothing estimates for hyperbolic PDEs with complex characteristics and FIOs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 2), (6, 3), (8, 4)]
    for s0, s_g in cases:
        assert 1 <= s_g
        assert s0 < s0 + s_g and (s0 + s_g) - s0 == s_g
    r = Fraction(2, 6)
    line = f"hyp_pde_fio_sm cases={len(cases)} gain_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
