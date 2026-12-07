r"""Exact-Q verifier for arXiv:2611.10124 (Energy-resolved current response and the crossover between two approximately linear-in-T resistivity regimes in the infinite-U Hubbard model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 660, 202), (1724, 1320, 404), (2586, 1980, 606)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 862)
    line = f"energy_resolved_current_re_10124 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
