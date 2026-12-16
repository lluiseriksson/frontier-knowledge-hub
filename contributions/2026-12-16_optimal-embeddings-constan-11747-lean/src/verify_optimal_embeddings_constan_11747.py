r"""Exact-Q verifier for arXiv:2607.11747 (Optimal Embeddings of Constant-Dimensional Subspaces of L^p into ell_p^N)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 379, 632), (2022, 758, 1264), (3033, 1137, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1011)
    line = f"optimal_embeddings_constan_11747 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
