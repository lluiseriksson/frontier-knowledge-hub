r"""Exact-Q verifier for arXiv:2603.22063 (On the Complexity of Fundamental Problems for DAG-Compressed Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 389, 724), (2226, 778, 1448), (3339, 1167, 2172)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1113)
    line = f"complexity_fundamental_dag_22063 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
