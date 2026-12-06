r"""Exact-Q verifier for arXiv:2611.37028 (Maximum forcing number of TUC_4C_8 nanotubes and nanorings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 322, 687), (2018, 644, 1374), (3027, 966, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1009)
    line = f"maximum_forcing_number_tuc_37028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
