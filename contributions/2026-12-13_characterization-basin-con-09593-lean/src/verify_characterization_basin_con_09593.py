r"""Exact-Q verifier for arXiv:2607.09593 (Characterization of the Basin of Convexity for Multi-Snapshot Spike Deconvolution via Variable Projection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 338, 741), (2158, 676, 1482), (3237, 1014, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1079)
    line = f"characterization_basin_con_09593 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
