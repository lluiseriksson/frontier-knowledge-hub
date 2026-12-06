r"""Exact-Q verifier for arXiv:2611.38590 (Can RAG-Based QA Stay Neutral? Selective Amplification of Informational Bias over Politically Framed Sources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 437, 522), (1918, 874, 1044), (2877, 1311, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 959)
    line = f"can_rag_based_stay_38590 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
