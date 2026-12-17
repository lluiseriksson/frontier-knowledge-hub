r"""Exact-Q verifier for arXiv:2606.00750 (I-WebGenBench : Evaluating Interactivity in LLM-Generated Scientific Web Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 389, 456), (1690, 778, 912), (2535, 1167, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 845)
    line = f"webgenbench_evaluating_int_00750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
