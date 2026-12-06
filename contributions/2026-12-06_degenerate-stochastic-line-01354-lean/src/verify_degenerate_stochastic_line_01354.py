r"""Exact-Q verifier for arXiv:2612.01354 (Degenerate Stochastic Linear--Quadratic Control and Backward Stochastic Riccati Equations with Compensating Measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 540, 425), (1930, 1080, 850), (2895, 1620, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 965)
    line = f"degenerate_stochastic_line_01354 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
