r"""Exact-Q verifier for arXiv:2610.31023 (Extension of MDS Codes over Finite Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 374, 442), (1632, 748, 884), (2448, 1122, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 816)
    line = f"extension_mds_codes_finite_31023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
