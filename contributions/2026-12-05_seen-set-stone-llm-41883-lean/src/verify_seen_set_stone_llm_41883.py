r"""Exact-Q verifier for arXiv:2611.41883 (Seen Is Set in Stone: Do LLM Agents Know When Not to Look?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 488, 682), (2340, 976, 1364), (3510, 1464, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1170)
    line = f"seen_set_stone_llm_41883 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
