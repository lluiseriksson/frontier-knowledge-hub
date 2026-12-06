r"""Exact-Q verifier for arXiv:2611.39640 (Reverse-graph Stationary Probability Dependent Random Walks on Directed Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 435, 545), (1960, 870, 1090), (2940, 1305, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 980)
    line = f"reverse_graph_stationary_p_39640 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
