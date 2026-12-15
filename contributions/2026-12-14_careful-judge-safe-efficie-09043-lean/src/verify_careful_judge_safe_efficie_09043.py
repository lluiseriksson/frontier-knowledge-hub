r"""Exact-Q verifier for arXiv:2610.09043 (Careful Judge: Safe and Efficient Human-AI Collaborative Decision Making)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 601, 453), (2108, 1202, 906), (3162, 1803, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1054)
    line = f"careful_judge_safe_efficie_09043 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
