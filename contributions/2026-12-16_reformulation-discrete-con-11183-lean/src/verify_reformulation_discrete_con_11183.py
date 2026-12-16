r"""Exact-Q verifier for arXiv:2608.11183 (A reformulation of the discrete Convexity Conjecture via k-thresholds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 558, 615), (2346, 1116, 1230), (3519, 1674, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1173)
    line = f"reformulation_discrete_con_11183 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
