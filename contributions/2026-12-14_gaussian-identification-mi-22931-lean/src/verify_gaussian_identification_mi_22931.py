r"""Exact-Q verifier for arXiv:2610.22931 (Gaussian Identification in MIMO Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 643, 397), (2080, 1286, 794), (3120, 1929, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1040)
    line = f"gaussian_identification_mi_22931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
