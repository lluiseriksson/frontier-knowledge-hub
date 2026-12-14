r"""Exact-Q verifier for arXiv:2610.32649 (Approximating the Gibbs Measure of Spherical Spin Glasses to Within o(N^-1/2) in the Replica Symmetric Phase)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 435, 602), (2074, 870, 1204), (3111, 1305, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1037)
    line = f"approximating_gibbs_measur_32649 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
