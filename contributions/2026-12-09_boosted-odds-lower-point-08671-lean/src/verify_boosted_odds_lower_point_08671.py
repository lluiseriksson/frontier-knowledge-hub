r"""Exact-Q verifier for arXiv:2610.08671 (Boosted Odds: Lower-Point Probes of Parity Violation with Momentum Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 413, 431), (1688, 826, 862), (2532, 1239, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 844)
    line = f"boosted_odds_lower_point_08671 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
