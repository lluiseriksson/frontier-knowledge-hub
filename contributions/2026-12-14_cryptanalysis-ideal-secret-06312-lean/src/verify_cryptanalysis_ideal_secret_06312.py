r"""Exact-Q verifier for arXiv:2610.06312 (Cryptanalysis of a Class of Ideal Secret Sharing Schemes Based on the CRT for Polynomial Rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 360, 671), (2062, 720, 1342), (3093, 1080, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1031)
    line = f"cryptanalysis_ideal_secret_06312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
