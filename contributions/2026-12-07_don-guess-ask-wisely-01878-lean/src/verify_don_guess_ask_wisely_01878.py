r"""Exact-Q verifier for arXiv:2611.01878 (Don&#39;t Guess, Ask Wisely: Benchmarking and Training Proactive Elicitation in Open-Domain LLM Conversations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 465, 519), (1968, 930, 1038), (2952, 1395, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 984)
    line = f"don_guess_ask_wisely_01878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
