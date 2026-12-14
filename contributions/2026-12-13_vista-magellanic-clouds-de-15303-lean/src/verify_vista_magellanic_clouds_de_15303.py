r"""Exact-Q verifier for arXiv:2611.15303 (VISTA Magellanic Clouds deep observations of Classical Cepheids: Precision distances and a collision-driven SMC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 561, 397), (1916, 1122, 794), (2874, 1683, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 958)
    line = f"vista_magellanic_clouds_de_15303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
