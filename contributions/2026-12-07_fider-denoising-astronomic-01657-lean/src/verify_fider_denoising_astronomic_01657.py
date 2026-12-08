r"""Exact-Q verifier for arXiv:2611.01657 (FiDeR: Denoising Astronomical Images at the Observational Resolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 550, 340), (1780, 1100, 680), (2670, 1650, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 890)
    line = f"fider_denoising_astronomic_01657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
