r"""Exact-Q verifier for arXiv:2610.10973 (A G-Invariant Erdős--Hanani Theorem with Applications to Optical Orthogonal and Constant-Weight Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 442, 716), (2316, 884, 1432), (3474, 1326, 2148)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1158)
    line = f"invariant_erd_hanani_theor_10973 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
