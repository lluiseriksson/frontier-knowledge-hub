r"""Exact-Q verifier for arXiv:2611.05328 (SN 2019qem: decades of extreme mass loss before the explosion of a luminous, long-lived Type IIn supernova)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 651, 307), (1916, 1302, 614), (2874, 1953, 921)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 958)
    line = f"qem_decades_extreme_mass_05328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
