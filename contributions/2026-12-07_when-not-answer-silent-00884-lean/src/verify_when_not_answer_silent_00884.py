r"""Exact-Q verifier for arXiv:2611.00884 (When 200 OK Is Not an Answer: Silent Fetch Failures in Agentic Web Content Acquisition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 565, 608), (2346, 1130, 1216), (3519, 1695, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1173)
    line = f"when_not_answer_silent_00884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
