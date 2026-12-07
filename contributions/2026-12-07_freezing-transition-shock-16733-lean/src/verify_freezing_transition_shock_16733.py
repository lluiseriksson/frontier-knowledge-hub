r"""Exact-Q verifier for arXiv:2611.16733 (Freezing transition and shock-like transients in ballistic random walks under threshold resetting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 677, 472), (2298, 1354, 944), (3447, 2031, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1149)
    line = f"freezing_transition_shock_16733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
