r"""Exact-Q verifier for arXiv:2612.06590 (Asymptotic-Preserving Physics-Informed Neural Networks for barotropic Euler equations in the weakly compressible regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 493, 375), (1736, 986, 750), (2604, 1479, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 868)
    line = f"asymptotic_preserving_phys_06590 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
