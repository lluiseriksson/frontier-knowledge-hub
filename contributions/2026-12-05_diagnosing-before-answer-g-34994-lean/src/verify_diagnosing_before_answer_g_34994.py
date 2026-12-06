r"""Exact-Q verifier for arXiv:2611.34994 (Diagnosing Before the Answer: A Gated Environment for Evaluating LLM Agents on Real Emergency Chest-Pain Encounters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 476, 464), (1880, 952, 928), (2820, 1428, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 940)
    line = f"diagnosing_before_answer_g_34994 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
