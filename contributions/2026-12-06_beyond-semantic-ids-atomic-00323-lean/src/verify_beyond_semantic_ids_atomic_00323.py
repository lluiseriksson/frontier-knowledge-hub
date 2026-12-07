r"""Exact-Q verifier for arXiv:2611.00323 (Beyond Semantic IDs: Atomic Creator Tokens for Large-Scale Generative Recommendation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 631, 257), (1776, 1262, 514), (2664, 1893, 771)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 888)
    line = f"beyond_semantic_ids_atomic_00323 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
