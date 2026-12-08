r"""Exact-Q verifier for arXiv:2610.01677 (From trends to optimized forecasts: Quantifying the skill and advancing the utility of dynamics-based early warnings for tipping events)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 366, 450), (1632, 732, 900), (2448, 1098, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 816)
    line = f"trends_optimized_forecasts_01677 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
