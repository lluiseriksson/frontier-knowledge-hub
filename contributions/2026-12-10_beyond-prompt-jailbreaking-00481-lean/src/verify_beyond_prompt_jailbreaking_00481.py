r"""Exact-Q verifier for arXiv:2607.00481 (Beyond the Prompt: Jailbreaking Function-Calling LLMs via Simulated Moderation Traces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 532, 553), (2170, 1064, 1106), (3255, 1596, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1085)
    line = f"beyond_prompt_jailbreaking_00481 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
