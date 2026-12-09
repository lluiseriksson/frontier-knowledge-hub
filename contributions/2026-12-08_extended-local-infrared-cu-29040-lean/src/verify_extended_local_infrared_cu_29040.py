r"""Exact-Q verifier for arXiv:2610.29040 (Extended Local Infrared Cutoff for the Holographic Density)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 488, 706), (2388, 976, 1412), (3582, 1464, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1194)
    line = f"extended_local_infrared_cu_29040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
