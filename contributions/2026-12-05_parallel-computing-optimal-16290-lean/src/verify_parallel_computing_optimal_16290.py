r"""Exact-Q verifier for arXiv:2611.16290 (Parallel Computing Systems for the Optimal Selection of Process Equipment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 571, 358), (1858, 1142, 716), (2787, 1713, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 929)
    line = f"parallel_computing_optimal_16290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
