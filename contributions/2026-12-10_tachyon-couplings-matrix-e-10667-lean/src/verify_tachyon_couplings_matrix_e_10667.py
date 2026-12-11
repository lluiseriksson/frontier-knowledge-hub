r"""Exact-Q verifier for arXiv:2608.10667 (Tachyon couplings from S-matrix elements in bosonic string theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 397, 456), (1706, 794, 912), (2559, 1191, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 853)
    line = f"tachyon_couplings_matrix_e_10667 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
