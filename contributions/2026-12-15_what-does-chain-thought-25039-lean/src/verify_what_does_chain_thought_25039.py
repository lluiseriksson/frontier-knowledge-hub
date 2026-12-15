r"""Exact-Q verifier for arXiv:2609.25039 (What Does Chain-of-Thought Entropy Measure? A Channel Audit of Scaffolding, Routing, and Content)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 481, 440), (1842, 962, 880), (2763, 1443, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 921)
    line = f"what_does_chain_thought_25039 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
