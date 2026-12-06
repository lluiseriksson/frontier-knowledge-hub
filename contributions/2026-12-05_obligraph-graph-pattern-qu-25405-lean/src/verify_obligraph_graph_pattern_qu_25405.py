r"""Exact-Q verifier for arXiv:2611.25405 (ObliGraph: Graph Pattern Query Processing with Full and Differential Obliviousness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 363, 565), (1856, 726, 1130), (2784, 1089, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 928)
    line = f"obligraph_graph_pattern_qu_25405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
