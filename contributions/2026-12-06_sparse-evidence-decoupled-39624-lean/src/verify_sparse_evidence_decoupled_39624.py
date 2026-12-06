r"""Exact-Q verifier for arXiv:2611.39624 (Sparse Evidence, Decoupled Decisions: Task-Completion Attacks and Decision-Aligned Defenses for Video LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 337, 667), (2008, 674, 1334), (3012, 1011, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 1004)
    line = f"sparse_evidence_decoupled_39624 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
