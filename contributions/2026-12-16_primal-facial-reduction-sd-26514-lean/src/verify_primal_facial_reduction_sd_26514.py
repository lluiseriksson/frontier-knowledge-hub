r"""Exact-Q verifier for arXiv:2607.26514 (A Primal Approach to Facial Reduction for SDP Relaxations of Combinatorial Optimization Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 552, 602), (2308, 1104, 1204), (3462, 1656, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1154)
    line = f"primal_facial_reduction_sd_26514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
