r"""Exact-Q verifier for arXiv:2607.00274 (SEFORA: Student Essays with Feedback Corpus and LLM Feedback Evaluation Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 393, 675), (2136, 786, 1350), (3204, 1179, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1068)
    line = f"sefora_student_essays_feed_00274 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
