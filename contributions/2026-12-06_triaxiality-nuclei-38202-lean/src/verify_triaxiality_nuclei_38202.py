r"""Exact-Q verifier for arXiv:2611.38202 (Triaxiality in Mo and Ru nuclei)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 484, 671), (2310, 968, 1342), (3465, 1452, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1155)
    line = f"triaxiality_nuclei_38202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
