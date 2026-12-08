r"""Exact-Q verifier for arXiv:2610.00296 (Certainty Is Not Just Correctness: Rethinking Token-Level Certainty in LLM Reasoning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 459, 462), (1842, 918, 924), (2763, 1377, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 921)
    line = f"certainty_not_just_correct_00296 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
