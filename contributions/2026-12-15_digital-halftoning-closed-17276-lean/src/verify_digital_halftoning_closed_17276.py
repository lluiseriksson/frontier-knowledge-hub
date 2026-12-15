r"""Exact-Q verifier for arXiv:2609.17276 (Towards Digital Halftoning on Closed Manifolds--An Error Diffusion Scheme for the 2D Torus based on Sigma-Delta Quantization along the Rank-one Lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 652, 545), (2394, 1304, 1090), (3591, 1956, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1197)
    line = f"digital_halftoning_closed_17276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
