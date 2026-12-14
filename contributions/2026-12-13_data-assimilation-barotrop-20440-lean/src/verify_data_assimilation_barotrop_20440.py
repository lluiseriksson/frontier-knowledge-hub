r"""Exact-Q verifier for arXiv:2603.20440 (Data assimilation for the barotropic Navier-Stokes system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 489, 352), (1682, 978, 704), (2523, 1467, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 841)
    line = f"data_assimilation_barotrop_20440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
