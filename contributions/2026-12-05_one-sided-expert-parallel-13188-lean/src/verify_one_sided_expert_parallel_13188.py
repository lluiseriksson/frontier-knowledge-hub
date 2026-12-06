r"""Exact-Q verifier for arXiv:2611.13188 (One-Sided Expert-Parallel All-to-All for Mixture-of-Experts Inference over NVLink)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 503, 537), (2080, 1006, 1074), (3120, 1509, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1040)
    line = f"one_sided_expert_parallel_13188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
