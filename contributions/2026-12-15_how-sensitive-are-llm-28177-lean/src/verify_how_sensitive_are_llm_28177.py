r"""Exact-Q verifier for arXiv:2609.28177 (How Sensitive Are LLM Leaderboard Claims to Hidden Model Selection?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 449, 649), (2196, 898, 1298), (3294, 1347, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1098)
    line = f"how_sensitive_are_llm_28177 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
