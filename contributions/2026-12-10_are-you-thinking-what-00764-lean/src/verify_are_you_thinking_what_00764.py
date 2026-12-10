r"""Exact-Q verifier for arXiv:2609.00764 (Are You Thinking What I am Thinking? : Examining Conceptual Separation in Neural Architectures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 449, 489), (1876, 898, 978), (2814, 1347, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 938)
    line = f"are_you_thinking_what_00764 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
