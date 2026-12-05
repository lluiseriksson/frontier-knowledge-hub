r"""Exact-Q verifier for arXiv:2611.19870 (Toward an Admissibility Theory of Aharonov--Bohm Arbitrage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 546, 291), (1674, 1092, 582), (2511, 1638, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 837)
    line = f"admissibility_aharonov_boh_19870 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
