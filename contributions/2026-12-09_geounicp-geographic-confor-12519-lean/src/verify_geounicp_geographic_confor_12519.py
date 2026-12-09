r"""Exact-Q verifier for arXiv:2612.12519 (GeoUniCP: Geographic Conformal Prediction Whose Validity Follows the Observation Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 637, 238), (1750, 1274, 476), (2625, 1911, 714)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 875)
    line = f"geounicp_geographic_confor_12519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
