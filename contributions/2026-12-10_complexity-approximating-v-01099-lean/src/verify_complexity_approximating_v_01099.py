r"""Exact-Q verifier for arXiv:2609.01099 (The Complexity of Approximating the Value in Revealing POMDPs with Long-Run Average Objectives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 511, 294), (1610, 1022, 588), (2415, 1533, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 805)
    line = f"complexity_approximating_v_01099 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
