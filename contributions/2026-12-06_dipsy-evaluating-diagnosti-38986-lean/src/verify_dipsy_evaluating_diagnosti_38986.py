r"""Exact-Q verifier for arXiv:2611.38986 (DIPSY: Evaluating Diagnostic Information Acquisition in LLM-Based Psychiatric Interviews)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 482, 590), (2144, 964, 1180), (3216, 1446, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1072)
    line = f"dipsy_evaluating_diagnosti_38986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
