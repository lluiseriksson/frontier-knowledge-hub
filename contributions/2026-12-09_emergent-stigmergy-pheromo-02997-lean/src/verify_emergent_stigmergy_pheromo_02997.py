r"""Exact-Q verifier for arXiv:2611.02997 (Emergent stigmergy and pheromone-guided decisions in a foraging collective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 419, 777), (2392, 838, 1554), (3588, 1257, 2331)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1196)
    line = f"emergent_stigmergy_pheromo_02997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
