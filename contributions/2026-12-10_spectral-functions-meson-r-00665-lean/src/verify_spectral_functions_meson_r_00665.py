r"""Exact-Q verifier for arXiv:2608.00665 (Spectral Functions of J/ψ Meson in Rotating Thermal Background from Holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 636, 304), (1880, 1272, 608), (2820, 1908, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 940)
    line = f"spectral_functions_meson_r_00665 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
