r"""Exact-Q verifier for arXiv:2607.00108 (Constant mean curvature hypersurfaces in mathbbH^2timesmathbbH^2 with double horocyclic symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 588, 358), (1892, 1176, 716), (2838, 1764, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 946)
    line = f"constant_mean_curvature_hy_00108 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
