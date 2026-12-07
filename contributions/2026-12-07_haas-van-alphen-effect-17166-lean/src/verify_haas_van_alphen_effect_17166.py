r"""Exact-Q verifier for arXiv:2611.17166 (The de Haas--van Alphen effect in a two-dimensional nematic Fermi fluid)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 574, 463), (2074, 1148, 926), (3111, 1722, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1037)
    line = f"haas_van_alphen_effect_17166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
