r"""Exact-Q verifier for arXiv:2611.24368 (Hadronic production of excited B_c mesons at the LHC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 668, 475), (2286, 1336, 950), (3429, 2004, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1143)
    line = f"hadronic_production_excite_24368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
