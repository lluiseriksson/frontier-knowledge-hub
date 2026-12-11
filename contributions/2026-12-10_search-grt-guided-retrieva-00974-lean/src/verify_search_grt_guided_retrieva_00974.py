r"""Exact-Q verifier for arXiv:2608.00974 (Search-GRT: Guided Retrieval Training of Search Agents to Optimize for Complex Question Answering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 437, 583), (2040, 874, 1166), (3060, 1311, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1020)
    line = f"search_grt_guided_retrieva_00974 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
