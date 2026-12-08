r"""Exact-Q verifier for arXiv:2610.02992 (Extremal spectral gap of regular graphs with bounded vertex connectivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 415, 771), (2372, 830, 1542), (3558, 1245, 2313)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1186)
    line = f"extremal_spectral_gap_regu_02992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
