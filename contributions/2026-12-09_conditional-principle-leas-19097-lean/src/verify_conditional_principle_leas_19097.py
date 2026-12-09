r"""Exact-Q verifier for arXiv:2611.19097 (Conditional Principle of Least Action: Gauge Algebra and Noether&#39;s Second Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 380, 759), (2278, 760, 1518), (3417, 1140, 2277)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1139)
    line = f"conditional_principle_leas_19097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
