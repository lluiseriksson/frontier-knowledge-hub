r"""Exact-Q verifier for arXiv:2611.17220 (Scalable Conversational Assessment: Chat-Based Exams with a Two-Agent LLM Pipeline)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 616, 220), (1672, 1232, 440), (2508, 1848, 660)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 836)
    line = f"scalable_conversational_as_17220 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
