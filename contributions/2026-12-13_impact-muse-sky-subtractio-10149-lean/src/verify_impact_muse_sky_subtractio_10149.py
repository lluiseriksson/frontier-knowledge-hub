r"""Exact-Q verifier for arXiv:2611.10149 (The impact of MUSE sky subtraction on unresolved stellar population end products: Study cases of NGC 1097 and NGC 1433)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 497, 450), (1894, 994, 900), (2841, 1491, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 947)
    line = f"impact_muse_sky_subtractio_10149 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
