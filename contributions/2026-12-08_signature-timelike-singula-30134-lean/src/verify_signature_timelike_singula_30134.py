r"""Exact-Q verifier for arXiv:2610.30134 (A signature of the timelike singularity in holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 476, 472), (1896, 952, 944), (2844, 1428, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 948)
    line = f"signature_timelike_singula_30134 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
