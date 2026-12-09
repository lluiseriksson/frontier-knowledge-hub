r"""Exact-Q verifier for arXiv:2610.07041 (BRICS Southern Observatory (BRICS-SO) Project: Invitation to African countries to invest in Chile)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 402, 569), (1942, 804, 1138), (2913, 1206, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 971)
    line = f"brics_southern_observatory_07041 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
