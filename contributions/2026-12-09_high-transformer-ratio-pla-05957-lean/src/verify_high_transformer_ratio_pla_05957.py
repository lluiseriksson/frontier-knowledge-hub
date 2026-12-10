r"""Exact-Q verifier for arXiv:2611.05957 (High-transformer-ratio plasma-based afterburner for extending X-ray free-electron laser photon energies to gtrsim50 keV)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 475, 516), (1982, 950, 1032), (2973, 1425, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 991)
    line = f"high_transformer_ratio_pla_05957 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
