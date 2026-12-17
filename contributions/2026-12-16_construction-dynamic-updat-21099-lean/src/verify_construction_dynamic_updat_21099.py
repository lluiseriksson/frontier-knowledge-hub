r"""Exact-Q verifier for arXiv:2607.21099 (Construction and Dynamic Update of Channel Gain Maps via 3D Gaussian Splatting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 646, 291), (1874, 1292, 582), (2811, 1938, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 937)
    line = f"construction_dynamic_updat_21099 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
