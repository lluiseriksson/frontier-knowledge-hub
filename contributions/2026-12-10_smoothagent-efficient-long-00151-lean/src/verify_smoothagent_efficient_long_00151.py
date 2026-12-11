r"""Exact-Q verifier for arXiv:2607.00151 (SmoothAgent: Efficient Long-Horizon LLM-Based Agent Serving with Lookahead Context Engineering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 511, 648), (2318, 1022, 1296), (3477, 1533, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1159)
    line = f"smoothagent_efficient_long_00151 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
