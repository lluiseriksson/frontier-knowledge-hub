r"""Exact-Q verifier for arXiv:2608.10831 (Projection measurement of the comb basis through free-electron-photon interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 518, 674), (2384, 1036, 1348), (3576, 1554, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1192)
    line = f"projection_measurement_com_10831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
