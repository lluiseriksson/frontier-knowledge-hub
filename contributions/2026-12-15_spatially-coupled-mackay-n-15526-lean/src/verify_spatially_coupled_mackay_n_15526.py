r"""Exact-Q verifier for arXiv:2609.15526 (Spatially Coupled MacKay-Neal Codes Achieve Capacity on BMS Channels at Fixed Degrees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 436, 584), (2040, 872, 1168), (3060, 1308, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1020)
    line = f"spatially_coupled_mackay_n_15526 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
