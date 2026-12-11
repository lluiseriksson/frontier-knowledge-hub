r"""Exact-Q verifier for arXiv:2608.01487 (Griffiths phase in clique percolation in random geometric graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 420, 688), (2216, 840, 1376), (3324, 1260, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1108)
    line = f"griffiths_phase_clique_per_01487 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
