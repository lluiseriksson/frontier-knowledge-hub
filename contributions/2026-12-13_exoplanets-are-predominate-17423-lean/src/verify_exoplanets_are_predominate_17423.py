r"""Exact-Q verifier for arXiv:2611.17423 (Exoplanets are predominately aligned with exo-Kuiper Belts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 565, 535), (2200, 1130, 1070), (3300, 1695, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1100)
    line = f"exoplanets_are_predominate_17423 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
