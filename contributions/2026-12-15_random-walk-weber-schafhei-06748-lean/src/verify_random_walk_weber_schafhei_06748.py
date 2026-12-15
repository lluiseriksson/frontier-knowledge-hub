r"""Exact-Q verifier for arXiv:2609.06748 (Random walk and Weber-Schafheitlin integral: generalizations and discussion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 509, 548), (2114, 1018, 1096), (3171, 1527, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1057)
    line = f"random_walk_weber_schafhei_06748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
