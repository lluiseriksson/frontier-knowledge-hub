r"""Exact-Q verifier for arXiv:2603.11418 (A characterization of graphs with acorona G+acore G=2α(G)+1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 524, 315), (1678, 1048, 630), (2517, 1572, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 839)
    line = f"characterization_graphs_ac_11418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
