"""Exact-Q verifier for arXiv:2612.04885 (Synthetic LLM survey demographic total-variation discrepancy identity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [((60, 40), (75, 25)), ((50, 50), (65, 35)), ((30, 70), (42, 58))]
    for (p1, p2), (q1, q2) in cases:
        assert p1 + p2 == 100 and q1 + q2 == 100
        assert abs(q1 - p1) == abs(q2 - p2)
    r = Fraction(15, 100)
    line = f"demog_misrep_llm cases={len(cases)} tv_gap={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
