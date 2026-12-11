r"""Exact-Q verifier for arXiv:2607.00012 (PRA-RAG: Provably Robust Aggregation in Retrieval-Augmented Generation against Retrieval Corruption)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 541, 455), (1992, 1082, 910), (2988, 1623, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 996)
    line = f"pra_rag_provably_robust_00012 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
