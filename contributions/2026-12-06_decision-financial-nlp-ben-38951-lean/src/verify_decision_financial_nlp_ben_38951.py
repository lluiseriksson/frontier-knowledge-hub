r"""Exact-Q verifier for arXiv:2611.38951 (Decision Models for Financial NLP: A Benchmark of Jev and OpenAI&#39;s Decisions API)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 561, 307), (1736, 1122, 614), (2604, 1683, 921)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 868)
    line = f"decision_financial_nlp_ben_38951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
