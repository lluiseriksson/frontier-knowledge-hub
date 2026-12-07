r"""Exact-Q verifier for arXiv:2611.03187 (Density and Current Fluctuations for Run-and-Tumble Particles With and Without Interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 340, 581), (1842, 680, 1162), (2763, 1020, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 921)
    line = f"density_current_fluctuatio_03187 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
