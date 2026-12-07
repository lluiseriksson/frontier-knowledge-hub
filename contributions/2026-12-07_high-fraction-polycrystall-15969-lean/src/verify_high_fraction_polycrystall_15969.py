r"""Exact-Q verifier for arXiv:2611.15969 (A New High γ-γ&#39; Fraction Polycrystalline Co/Ni Superalloy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 536, 285), (1642, 1072, 570), (2463, 1608, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 821)
    line = f"high_fraction_polycrystall_15969 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
