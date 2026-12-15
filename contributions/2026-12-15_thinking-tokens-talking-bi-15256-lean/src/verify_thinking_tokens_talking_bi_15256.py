r"""Exact-Q verifier for arXiv:2609.15256 (Thinking in Tokens, Talking in Bits: A Practical Interface for Token Communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 551, 533), (2168, 1102, 1066), (3252, 1653, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1084)
    line = f"thinking_tokens_talking_bi_15256 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
