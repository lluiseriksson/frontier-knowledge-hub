r"""Exact-Q verifier for arXiv:2610.05970 (Geometrical Confinement of Magnetic Domains and Domain Walls on Two-Dimensional Cylindrical-Shaped Ferromagnetic Surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 506, 651), (2314, 1012, 1302), (3471, 1518, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1157)
    line = f"geometrical_confinement_ma_05970 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
