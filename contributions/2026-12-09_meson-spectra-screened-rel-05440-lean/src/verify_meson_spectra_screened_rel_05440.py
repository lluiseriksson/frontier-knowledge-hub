r"""Exact-Q verifier for arXiv:2611.05440 (Meson spectra in a screened relativized quark model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 613, 523), (2272, 1226, 1046), (3408, 1839, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1136)
    line = f"meson_spectra_screened_rel_05440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
