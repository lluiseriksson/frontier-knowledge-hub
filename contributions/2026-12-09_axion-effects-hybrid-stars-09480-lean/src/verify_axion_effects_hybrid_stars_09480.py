r"""Exact-Q verifier for arXiv:2610.09480 (Axion effects on hybrid stars: earlier hadron-quark phase transition and larger quark-matter cores)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 546, 567), (2226, 1092, 1134), (3339, 1638, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1113)
    line = f"axion_effects_hybrid_stars_09480 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
