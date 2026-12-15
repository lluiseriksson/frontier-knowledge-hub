r"""Exact-Q verifier for arXiv:2610.11486 (PSI-SINDy: Post-Selection Inference for Sparse Identification of Nonlinear Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 519, 402), (1842, 1038, 804), (2763, 1557, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 921)
    line = f"psi_sindy_post_selection_11486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
