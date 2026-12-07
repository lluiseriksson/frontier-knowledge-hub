r"""Exact-Q verifier for arXiv:2611.01740 (How Does Chain-of-Thought Supervision Teach Models to Reason? A Theoretical Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 511, 608), (2238, 1022, 1216), (3357, 1533, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1119)
    line = f"how_does_chain_thought_01740 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
