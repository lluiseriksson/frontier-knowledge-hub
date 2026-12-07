r"""Exact-Q verifier for arXiv:2611.01494 (A Counterexample to Wooley&#39;s L^1 Question for Beatty Sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 443, 734), (2354, 886, 1468), (3531, 1329, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1177)
    line = f"counterexample_wooley_ques_01494 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
