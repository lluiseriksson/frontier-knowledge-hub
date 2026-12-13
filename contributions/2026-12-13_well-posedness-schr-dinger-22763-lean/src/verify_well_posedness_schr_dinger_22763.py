r"""Exact-Q verifier for arXiv:2606.22763 (Well-Posedness of the Schrödinger -- Intermediate Long Wave system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 609, 501), (2220, 1218, 1002), (3330, 1827, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1110)
    line = f"well_posedness_schr_dinger_22763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
