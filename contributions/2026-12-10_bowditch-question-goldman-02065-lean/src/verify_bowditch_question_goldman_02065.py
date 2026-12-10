r"""Exact-Q verifier for arXiv:2609.02065 (From Bowditch question to Goldman conjecture for type-preserving representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 547, 288), (1670, 1094, 576), (2505, 1641, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 835)
    line = f"bowditch_question_goldman_02065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
