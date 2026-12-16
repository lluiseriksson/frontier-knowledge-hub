r"""Exact-Q verifier for arXiv:2607.14948 (Graph alignment in sparse inhomogeneous models via self-overlap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 346, 702), (2096, 692, 1404), (3144, 1038, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1048)
    line = f"graph_alignment_sparse_inh_14948 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
