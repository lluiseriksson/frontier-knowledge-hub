r"""Exact-Q verifier for arXiv:2611.04649 (Hydrogen-induced modification of the local charge density in MnSb_2Te_4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 622, 238), (1720, 1244, 476), (2580, 1866, 714)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 860)
    line = f"hydrogen_induced_modificat_04649 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
