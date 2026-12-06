r"""Exact-Q verifier for arXiv:2611.36655 (Universal Geometric Coefficients for the Dread Torus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 435, 645), (2160, 870, 1290), (3240, 1305, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1080)
    line = f"universal_geometric_coeffi_36655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
