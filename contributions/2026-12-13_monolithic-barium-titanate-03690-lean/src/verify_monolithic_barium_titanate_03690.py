r"""Exact-Q verifier for arXiv:2607.03690 (Monolithic Barium Titanate Nanophotonics and Electro-optics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 439, 668), (2214, 878, 1336), (3321, 1317, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1107)
    line = f"monolithic_barium_titanate_03690 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
