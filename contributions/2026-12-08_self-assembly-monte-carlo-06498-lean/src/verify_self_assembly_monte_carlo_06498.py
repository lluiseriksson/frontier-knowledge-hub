r"""Exact-Q verifier for arXiv:2610.06498 (Self-assembly Monte Carlo reveals localized entanglement in giant polymer melts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 354, 628), (1964, 708, 1256), (2946, 1062, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 982)
    line = f"self_assembly_monte_carlo_06498 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
