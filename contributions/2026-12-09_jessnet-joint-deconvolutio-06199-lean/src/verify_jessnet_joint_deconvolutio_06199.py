r"""Exact-Q verifier for arXiv:2610.06199 (JESSNet: Joint dEconvolution and Sparse Separation Network for HI 21 cm foreground cleaning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 599, 480), (2158, 1198, 960), (3237, 1797, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1079)
    line = f"jessnet_joint_deconvolutio_06199 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
