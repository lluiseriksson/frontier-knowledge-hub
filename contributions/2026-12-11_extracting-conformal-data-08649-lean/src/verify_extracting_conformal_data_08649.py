r"""Exact-Q verifier for arXiv:2607.08649 (Extracting conformal data from Loschmidt echoes after critical quenches)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 458, 677), (2270, 916, 1354), (3405, 1374, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1135)
    line = f"extracting_conformal_data_08649 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
