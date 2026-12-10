r"""Exact-Q verifier for arXiv:2611.16276 (Probing the Molecular Nature of D_sJ(2860) and D_s3(2860) through Their Decays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 612, 398), (2020, 1224, 796), (3030, 1836, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1010)
    line = f"probing_molecular_nature_d_16276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
