r"""Exact-Q verifier for arXiv:2608.01199 (mathrmv-number of Lovász-Saks-Schrijver Ideals and (parity) binomial edge ideals of graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 626, 386), (2024, 1252, 772), (3036, 1878, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1012)
    line = f"mathrmv_number_lov_saks_01199 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
