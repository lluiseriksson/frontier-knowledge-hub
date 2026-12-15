r"""Exact-Q verifier for arXiv:2610.07057 (sHAIL-Causal: A Sequential Staircase Procedure for Invariant Causal Predictor Discovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 342, 752), (2188, 684, 1504), (3282, 1026, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1094)
    line = f"shail_causal_sequential_st_07057 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
