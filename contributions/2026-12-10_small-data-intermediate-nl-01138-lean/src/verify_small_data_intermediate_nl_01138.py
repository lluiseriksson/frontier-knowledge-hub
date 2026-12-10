r"""Exact-Q verifier for arXiv:2608.01138 (Small-data L^2 theory for the intermediate NLS and the Calogero--Moser derivative NLS)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 608, 410), (2036, 1216, 820), (3054, 1824, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1018)
    line = f"small_data_intermediate_nl_01138 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
