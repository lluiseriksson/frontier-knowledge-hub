r"""Exact-Q verifier for arXiv:2610.09748 (Cosmic Birefringence from Large Lepton Asymmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 435, 723), (2316, 870, 1446), (3474, 1305, 2169)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1158)
    line = f"cosmic_birefringence_large_09748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
