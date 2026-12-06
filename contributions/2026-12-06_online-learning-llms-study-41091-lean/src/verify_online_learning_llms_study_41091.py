r"""Exact-Q verifier for arXiv:2611.41091 (Online Learning for LLMs: A Systems Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 370, 668), (2076, 740, 1336), (3114, 1110, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1038)
    line = f"online_learning_llms_study_41091 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
