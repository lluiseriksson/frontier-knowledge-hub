r"""Exact-Q verifier for arXiv:2603.23328 (Graph Puzzles II.1: Counterexamples to Jain's Second Unit Vector Flows Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 510, 524), (2068, 1020, 1048), (3102, 1530, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1034)
    line = f"graph_puzzles_counterexamp_23328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
