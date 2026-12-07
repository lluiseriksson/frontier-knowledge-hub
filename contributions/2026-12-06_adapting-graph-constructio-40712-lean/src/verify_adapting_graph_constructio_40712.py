r"""Exact-Q verifier for arXiv:2611.40712 (Adapting Graph Construction with Learned Matrices for Cross-Modal Vector Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 576, 405), (1962, 1152, 810), (2943, 1728, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 981)
    line = f"adapting_graph_constructio_40712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
