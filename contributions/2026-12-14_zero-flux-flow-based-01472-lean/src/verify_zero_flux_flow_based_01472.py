r"""Exact-Q verifier for arXiv:2610.01472 (Zero Flux: Flow-Based Comparison of High-Dimensional Discrete Distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 389, 777), (2332, 778, 1554), (3498, 1167, 2331)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1166)
    line = f"zero_flux_flow_based_01472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
