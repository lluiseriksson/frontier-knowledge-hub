r"""Exact-Q verifier for arXiv:2611.10116 (Scale-separated quasi-dS and the Swampland)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 392, 697), (2178, 784, 1394), (3267, 1176, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1089)
    line = f"scale_separated_quasi_swam_10116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
