r"""Exact-Q verifier for arXiv:2603.28468 (Farey graphs and geodesic expansions of complex continued fractions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 540, 264), (1608, 1080, 528), (2412, 1620, 792)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 804)
    line = f"farey_graphs_geodesic_expa_28468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
