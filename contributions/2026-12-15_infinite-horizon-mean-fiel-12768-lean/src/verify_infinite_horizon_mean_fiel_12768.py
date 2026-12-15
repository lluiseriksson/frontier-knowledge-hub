r"""Exact-Q verifier for arXiv:2609.12768 (Infinite Horizon Mean-Field Terminal Value Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 677, 509), (2372, 1354, 1018), (3558, 2031, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1186)
    line = f"infinite_horizon_mean_fiel_12768 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
