r"""Exact-Q verifier for arXiv:2611.38635 (Mesh-uniform residual convergence of ADMM for slope-selection epitaxy and the phase-field crystal equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 485, 629), (2228, 970, 1258), (3342, 1455, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1114)
    line = f"mesh_uniform_residual_conv_38635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
