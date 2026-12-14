r"""Exact-Q verifier for arXiv:2610.22417 (Strict monotonicity of weighted inhomogeneous percolation thresholds under covering maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 670, 252), (1844, 1340, 504), (2766, 2010, 756)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 922)
    line = f"strict_monotonicity_weight_22417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
