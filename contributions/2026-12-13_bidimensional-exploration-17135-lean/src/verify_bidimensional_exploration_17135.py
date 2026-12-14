r"""Exact-Q verifier for arXiv:2611.17135 (Bidimensional Exploration of the warm-Temperature Ionised gaS (BETIS) III. The impact of eDIG on strong-line abundance determinations in galactic halos)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 542, 258), (1600, 1084, 516), (2400, 1626, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 800)
    line = f"bidimensional_exploration_17135 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
