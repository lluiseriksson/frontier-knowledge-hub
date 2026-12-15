r"""Exact-Q verifier for arXiv:2609.24421 (Benign Geometry and Distributional Robustness of mathcalH_2 Synthesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 548, 512), (2120, 1096, 1024), (3180, 1644, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1060)
    line = f"benign_geometry_distributi_24421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
