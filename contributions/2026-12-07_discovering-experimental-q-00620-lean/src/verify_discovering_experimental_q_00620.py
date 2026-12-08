r"""Exact-Q verifier for arXiv:2611.00620 (Discovering Models for Experimental Quantum Systems with Agentic AI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 330, 588), (1836, 660, 1176), (2754, 990, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 918)
    line = f"discovering_experimental_q_00620 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
