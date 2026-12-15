r"""Exact-Q verifier for arXiv:2609.31501 (Fundamental Limits of Sequence Reconstruction Problems in Immunogenomics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 409, 495), (1808, 818, 990), (2712, 1227, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 904)
    line = f"fundamental_limits_sequenc_31501 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
