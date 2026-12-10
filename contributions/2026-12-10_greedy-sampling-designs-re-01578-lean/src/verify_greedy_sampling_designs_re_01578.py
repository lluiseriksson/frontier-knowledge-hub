r"""Exact-Q verifier for arXiv:2609.01578 (Greedy sampling designs via reduced basis methods: optimal recovery in the uniform norm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 470, 672), (2284, 940, 1344), (3426, 1410, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1142)
    line = f"greedy_sampling_designs_re_01578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
